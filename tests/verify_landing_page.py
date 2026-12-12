"""Verificação estática e E2E Playwright da landing page sob o subpath /Tudo_Isso_e_fe/."""

from __future__ import annotations

import functools
import http.server
import json
import os
import re
import socketserver
import sys
import tempfile
import threading
from pathlib import Path

import cv2
import pytest
from playwright.sync_api import expect, sync_playwright

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
EXPECTED_PIX = (
    "00020101021126360014br.gov.bcb.pix0114+554198436515352040000"
    "53039865802BR5920EDGAR CAVALLI JUNIOR6008BRASILIA62080504SXQR63042E7E"
)


class SubpathHandler(http.server.SimpleHTTPRequestHandler):
    """Serve o diretório raiz sob o prefixo /Tudo_Isso_e_fe/ simulando GitHub Pages."""

    def translate_path(self, path: str) -> str:
        clean = path.split("?", 1)[0].split("#", 1)[0]
        prefix = "/Tudo_Isso_e_fe"
        if clean == prefix:
            clean = "/"
        elif clean.startswith(prefix + "/"):
            clean = clean[len(prefix) :]
        else:
            # Fora do subpath, força 404 para provar que nenhum ativo usa raiz "/"
            return str(ROOT / "__non_existent_outside_subpath__")
        rel = clean.lstrip("/")
        return str(ROOT / rel)

    def log_message(self, format: str, *args: object) -> None:  # noqa: A002
        return


@pytest.fixture(scope="module")
def subpath_server() -> str:
    handler = functools.partial(SubpathHandler, directory=str(ROOT))
    socketserver.TCPServer.allow_reuse_address = True
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{port}/Tudo_Isso_e_fe/"
    server.shutdown()
    server.server_close()


def test_static_files_seo_and_pix_integrity() -> None:
    assert (ROOT / ".nojekyll").exists()
    assert (ROOT / "CNAME.custom-domain").read_text(encoding="utf-8").strip() == "tudoissoefe.com.br"
    assert not (ROOT / "CNAME").exists(), "CNAME não deve estar ativo por padrão para não quebrar /Tudo_Isso_e_fe/"

    html = (ROOT / "index.html").read_text(encoding="utf-8")
    assert "<nav" not in html.lower(), "Menu de navegação no topo é proibido"
    assert 'src=""' not in html, "Proibido <img src=''> fantasma"
    assert "https://tudoissoefe.com.br/" in html
    assert "1987" not in html, "Data 1987 deve permanecer removida"
    assert "[PLACEHOLDER — Endosso" not in html, "Placeholders de endossos devem permanecer removidos"
    assert "O começo na Faculdade Espírita" in html
    assert "Carmen Silvia" in html
    assert "Coordenador de Planejamento e Compras da Secretaria de Educação do Paraná" in html

    # Garantir que referências locais são relativas (./) e não absolutas (/)
    local_refs = re.findall(r'(?:href|src)="([^"]+)"', html)
    for ref in local_refs:
        if ref.startswith(("http://", "https://", "#")):
            continue
        assert ref.startswith("./"), f"Referência local deve ser relativa (./): {ref}"

    # Validar JSON-LD @type Book
    ld_match = re.search(
        r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', html, flags=re.S
    )
    assert ld_match, "JSON-LD ausente"
    ld_data = json.loads(ld_match.group(1))
    assert ld_data["@type"] == "Book"
    assert ld_data["author"]["name"] == "Edgar Cavalli Junior"
    assert ld_data["publisher"]["name"] == "Editora Mironga"
    assert ld_data["offers"]["lowPrice"] == "57.00"
    assert ld_data["offers"]["highPrice"] == "280.00"

    # Revalidar PIX no HTML vs QR Code PNG recortado
    pix_match = re.search(r'id="pix-code"[^>]*value="([^"]+)"', html)
    assert pix_match and pix_match.group(1) == EXPECTED_PIX
    assert len(EXPECTED_PIX) == 129

    qr_img = cv2.imread(str(ROOT / "assets" / "qrcode-pix.png"))
    detector = cv2.QRCodeDetector()
    decoded, _, _ = detector.detectAndDecode(qr_img)
    if not decoded:
        gray = cv2.cvtColor(qr_img, cv2.COLOR_BGR2GRAY)
        upscaled = cv2.resize(gray, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)
        decoded, _, _ = detector.detectAndDecode(upscaled)
    assert decoded == EXPECTED_PIX


@pytest.mark.parametrize(
    ("name", "width", "height"),
    [
        ("desktop", 1440, 900),
        ("notebook", 1366, 768),
        ("mobile", 375, 812),
    ],
)
def test_e2e_viewports_and_screenshots(subpath_server: str, name: str, width: int, height: int) -> None:
    out_dir = Path(tempfile.gettempdir()) / "antigravity_Tudo_Isso_e_fe"
    out_dir.mkdir(parents=True, exist_ok=True)

    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(viewport={"width": width, "height": height})
        page = context.new_page()

        console_errors: list[str] = []
        failed_requests: list[str] = []

        page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
        page.on("pageerror", lambda err: console_errors.append(str(err)))
        page.on(
            "response",
            lambda res: failed_requests.append(f"{res.status} {res.url}")
            if res.status >= 400 and "fonts.googleapis" not in res.url
            else None,
        )

        page.goto(subpath_server, wait_until="networkidle")

        # Verificar ausência de overflow horizontal
        metrics = page.evaluate(
            "() => ({ sw: document.documentElement.scrollWidth, iw: window.innerWidth })"
        )
        assert metrics["sw"] <= metrics["iw"], f"Overflow horizontal em {name}: {metrics}"

        # Verificar imagem principal carregada
        img_ok = page.evaluate(
            "() => { const img = document.querySelector('.hero-book-stage img'); return img && img.complete && img.naturalWidth > 0; }"
        )
        assert img_ok, "Imagem da capa não carregou sob /Tudo_Isso_e_fe/"

        page.screenshot(path=str(out_dir / f"landing_{name}.png"), full_page=True)
        browser.close()

        assert not console_errors, f"Erros de console em {name}: {console_errors}"
        assert not failed_requests, f"Requisições falhas em {name}: {failed_requests}"


def test_e2e_interactive_preorder_pix_and_sample_form(subpath_server: str) -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(
            viewport={"width": 375, "height": 812},
            permissions=["clipboard-read", "clipboard-write"],
        )
        page = context.new_page()
        page.goto(subpath_server, wait_until="networkidle")

        # Testar seleção das 5 opções de apoio e atualização do link WhatsApp
        expected_snippets = [
            "R%2457",
            "1%20livro%20autografado%20%2B%201%20caneca",
            "2%20livros%20autografados",
            "Combo%202%20livros%20autografados%20%2B%201%20caneca",
            "lista%20de%20agradecimentos",
        ]
        for idx, snippet in enumerate(expected_snippets, start=1):
            label = page.locator(f'label[for="tier-{idx}"]')
            label.click()
            assert page.locator(f"#tier-{idx}").is_checked()
            href = page.locator("#whatsapp-cta").get_attribute("href") or ""
            assert "wa.me/5541984365153" in href
            assert snippet in href

        # Testar cópia PIX Copia e Cola
        page.locator("#copy-pix-btn").click()
        expect(page.locator("#pix-feedback")).to_contain_text("Código PIX copiado")
        copied_val = page.evaluate("() => navigator.clipboard.readText()")
        assert copied_val == EXPECTED_PIX

        # Testar formulário de degustação (fallback amigável sem ID Formspree)
        page.locator("#sample-email").fill("leitor@exemplo.com.br")
        page.locator('#sample-form button[type="submit"]').click()
        sample_fb = page.locator("#sample-feedback").inner_text()
        assert "E-mail anotado" in sample_fb
        assert page.locator("#sample-feedback a").get_attribute("href").startswith("https://wa.me/5541984365153")

        browser.close()
