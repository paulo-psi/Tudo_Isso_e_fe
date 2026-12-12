"""Utilitário para alternar a URL base (subpath /Tudo_Isso_e_fe ou domínio próprio CNAME)."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
INDEX_HTML = ROOT / "index.html"
CNAME_FILE = ROOT / "CNAME"

DEFAULT_URL = "https://paulo-psi.github.io/Tudo_Isso_e_fe/"


def normalize_url(url: str) -> str:
    clean = url.strip()
    if not clean.startswith(("https://", "http://")):
        clean = "https://" + clean
    if not clean.endswith("/"):
        clean += "/"
    return clean


def update_index_urls(base_url: str) -> None:
    html = INDEX_HTML.read_text(encoding="utf-8")
    current_match = re.search(r'<link rel="canonical" href="([^"]+)">', html)
    if not current_match:
        raise RuntimeError("Tag canonical não encontrada em index.html")
    old_base = current_match.group(1)
    if not old_base.endswith("/"):
        old_base += "/"

    updated = html.replace(old_base, base_url)
    INDEX_HTML.write_text(updated, encoding="utf-8")
    print(f"[OK] index.html atualizado de '{old_base}' para '{base_url}'")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Configura URL canônica/Open Graph e arquivo CNAME do projeto."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "--url",
        help="URL base com subpath (ex.: https://paulo-psi.github.io/Tudo_Isso_e_fe/ ou https://meudominio.com.br/Tudo_Isso_e_fe/)",
    )
    group.add_argument(
        "--custom-domain",
        help="Domínio raiz próprio para ativar CNAME no GitHub Pages (ex.: tudoissoefe.com.br)",
    )
    args = parser.parse_args()

    if args.custom_domain:
        domain = args.custom_domain.strip().lower().removeprefix("https://").removeprefix("http://").strip("/")
        CNAME_FILE.write_text(domain + "\n", encoding="utf-8")
        update_index_urls(f"https://{domain}/")
        print(f"[OK] Arquivo CNAME ativado para '{domain}'")
    else:
        base_url = normalize_url(args.url)
        if CNAME_FILE.exists():
            CNAME_FILE.unlink()
            print("[OK] Arquivo CNAME removido para operação segura em subpath.")
        update_index_urls(base_url)


if __name__ == "__main__":
    main()
