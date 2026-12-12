"""Pipeline determinístico de preparação e verificação dos assets visuais."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

import cv2
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
ORIGINALS_DIR = ASSETS_DIR / "originais"

DEFAULT_BOOK = ORIGINALS_DIR / "mockup-livro-caneca.jpg"
DEFAULT_POSTER = ORIGINALS_DIR / "cartaz-pre-venda.jpg"

EXPECTED_PIX_PAYLOAD = (
    "00020101021126360014br.gov.bcb.pix0114+554198436515352040000"
    "53039865802BR5920EDGAR CAVALLI JUNIOR6008BRASILIA62080504SXQR63042E7E"
)


def decode_qr(image_path: Path) -> str:
    """Decodifica um QR Code com fallback de upscaling bicúbico."""
    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(f"Imagem não encontrada: {image_path}")
    detector = cv2.QRCodeDetector()
    data, _, _ = detector.detectAndDecode(img)
    if not data:
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        upscaled = cv2.resize(gray, None, fx=2.0, fy=2.0, interpolation=cv2.INTER_CUBIC)
        data, _, _ = detector.detectAndDecode(upscaled)
    return data


def build_assets(src_book: Path = DEFAULT_BOOK, src_poster: Path = DEFAULT_POSTER) -> None:
    """Gera os ativos otimizados preservando 100% da arte original."""
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    ORIGINALS_DIR.mkdir(parents=True, exist_ok=True)

    dst_book = ORIGINALS_DIR / "mockup-livro-caneca.jpg"
    dst_poster = ORIGINALS_DIR / "cartaz-pre-venda.jpg"
    if src_book.resolve() != dst_book.resolve():
        shutil.copy2(src_book, dst_book)
    if src_poster.resolve() != dst_poster.resolve():
        shutil.copy2(src_poster, dst_poster)

    with Image.open(dst_book) as book_img:
        rgb_book = book_img.convert("RGB")
        rgb_book.save(ASSETS_DIR / "capa.webp", "WEBP", quality=85, method=6)
        rgb_book.save(ASSETS_DIR / "capa.jpg", "JPEG", quality=88, optimize=True)

        # Open Graph 1200x630 (fundo creme #FEF1E0 + foto centralizada em proporção)
        og_canvas = Image.new("RGB", (1200, 630), (254, 241, 224))
        scale = min(1120 / rgb_book.width, 570 / rgb_book.height)
        resized = rgb_book.resize(
            (int(rgb_book.width * scale), int(rgb_book.height * scale)),
            Image.Resampling.LANCZOS,
        )
        offset_x = (1200 - resized.width) // 2
        offset_y = (630 - resized.height) // 2
        og_canvas.paste(resized, (offset_x, offset_y))
        og_canvas.save(ASSETS_DIR / "og-share.jpg", "JPEG", quality=88, optimize=True)

    with Image.open(dst_poster) as poster_img:
        w, h = poster_img.size  # 682x1024
        # Recorte do emblema superior da Editora Mironga (sem título PRÉ-VENDA)
        logo_crop = poster_img.crop((int(w * 0.34), int(h * 0.015), int(w * 0.66), int(h * 0.185)))
        logo_crop.convert("RGB").save(ASSETS_DIR / "editora-mironga.webp", "WEBP", quality=90, method=6)

        # Recorte nítido do QR Code PIX oficial (canto inferior direito)
        qr_crop = poster_img.crop((int(w * 0.72), int(h * 0.805), int(w * 0.945), int(h * 0.965)))
        qr_crop.convert("RGB").save(ASSETS_DIR / "qrcode-pix.png", "PNG", optimize=True)


def verify_assets() -> None:
    """Valida dimensões, peso e integridade do QR Code PIX."""
    capa_webp = ASSETS_DIR / "capa.webp"
    capa_jpg = ASSETS_DIR / "capa.jpg"
    qr_png = ASSETS_DIR / "qrcode-pix.png"
    logo_webp = ASSETS_DIR / "editora-mironga.webp"
    og_jpg = ASSETS_DIR / "og-share.jpg"

    for path in (capa_webp, capa_jpg, qr_png, logo_webp, og_jpg):
        if not path.exists() or path.stat().st_size == 0:
            raise AssertionError(f"Asset ausente ou vazio: {path}")

    webp_kb = capa_webp.stat().st_size / 1024
    if webp_kb > 120:
        raise AssertionError(f"capa.webp acima de 120 KB: {webp_kb:.1f} KB")

    with Image.open(og_jpg) as og_im:
        if og_im.size != (1200, 630):
            raise AssertionError(f"og-share.jpg dimensão inválida: {og_im.size}")

    decoded = decode_qr(qr_png)
    if decoded != EXPECTED_PIX_PAYLOAD:
        raise AssertionError(
            f"QR Code PIX divergente! Esperado ({len(EXPECTED_PIX_PAYLOAD)}): "
            f"{EXPECTED_PIX_PAYLOAD} | Obtido ({len(decoded)}): {decoded}"
        )

    print(
        f"PASS: capa.webp ({webp_kb:.1f} KB), qrcode-pix.png decoded "
        f"({len(decoded)} chars, CRC {decoded[-4:]}), og-share.jpg (1200x630)"
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepara e valida os assets da landing page.")
    parser.add_argument("--verify", action="store_true", help="Apenas verifica os assets existentes.")
    parser.add_argument("--book", type=Path, default=DEFAULT_BOOK, help="Caminho opcional da foto original do livro.")
    parser.add_argument("--poster", type=Path, default=DEFAULT_POSTER, help="Caminho opcional do cartaz original.")
    args = parser.parse_args()

    if not args.verify:
        build_assets(src_book=args.book, src_poster=args.poster)
    verify_assets()


if __name__ == "__main__":
    main()
