# Changelog

## [1.0.0] - 2026-12-12
### Added
- Landing page oficial de pré-venda do livro *"Tudo isso é fé! A história do Terreiro de Umbanda do Pai Maneco"* (`index.html`, `styles.css`).
- Pipeline de otimização e verificação de assets (`scripts/prepare_assets.py`) preservando 100% das artes originais (`capa.webp`, `capa.jpg`, `qrcode-pix.png`, `editora-mironga.webp`, `og-share.jpg`).
- Seletor interativo das 5 opções oficiais de apoio (`R$57` a `R$280`) com **PIX Copia e Cola** (BRCode oficial de 129 caracteres) e link dinâmico para envio de comprovante no **WhatsApp (`41 98436-5153`)**.
- Suporte nativo para publicação imediata em `/Tudo_Isso_e_fe/` (`https://paulo-psi.github.io/Tudo_Isso_e_fe/`) via `.nojekyll` + alternador seguro `scripts/set_base_url.py` e `CNAME.custom-domain`.
- Suíte de testes automatizados E2E Playwright (`tests/verify_landing_page.py`) cobrindo `1440×900`, `1366×768` e `375×812`.
