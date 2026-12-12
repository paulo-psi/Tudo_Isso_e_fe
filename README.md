# Tudo isso é fé! — Landing Page Oficial de Pré-Venda

Landing page minimalista, acessível (**WCAG AAA**) e otimizada para conversão da pré-venda do livro **"Tudo isso é fé! A história do Terreiro de Umbanda do Pai Maneco"**, de **Edgar Cavalli Junior** (**Editora Mironga**), pronta para publicação imediata no GitHub Pages.

## Estrutura do Projeto

- `index.html`: Página semântica completa (Hero 2 colunas, 4 pilares da obra, seletor interativo das 5 opções de apoio com **PIX Copia e Cola + QR Code + WhatsApp**, formulário de degustação, placeholders de endossos, biografia e Schema.org `Book`).
- `styles.css`: Design system modular com variáveis `:root` extraídas diretamente das artes oficiais (`#FFFDF1`, `#F8EBDB`, `#FEF1E0`, `#0B0903`, `#4A3F3A`, `#871419`), tipografia fluida `clamp()` e efeito hover 3D suave.
- `assets/`: Imagens otimizadas (`capa.webp`, `capa.jpg`, `qrcode-pix.png`, `editora-mironga.webp`, `og-share.jpg`) referenciadas com caminhos estritamente relativos (`./assets/...`).
- `.nojekyll`: Desativa o processamento Jekyll no GitHub Pages.
- `CNAME.custom-domain` & `scripts/set_base_url.py`: Template e script para ativar domínio próprio futuro sem quebrar a URL imediata em subpath.

---

## Modo A: Publicação Imediata no GitHub Pages (`/Tudo_Isso_e_fe`)

Por padrão, o projeto vem calibrado para operar gratuitamente no minuto zero sob o endereço **`https://paulo-psi.github.io/Tudo_Isso_e_fe/`** (ou em qualquer subpasta `/Tudo_Isso_e_fe/`).

```powershell
# 1. Na raiz do projeto, criar o repositório público no GitHub e enviar os arquivos
gh repo create paulo-psi/Tudo_Isso_e_fe --public --source=. --remote=origin --push

# 2. Caso já tenha criado o repositório manualmente no GitHub:
git branch -M main
git remote add origin https://github.com/paulo-psi/Tudo_Isso_e_fe.git
git push -u origin main
```

Depois do `push`:
1. Acesse no GitHub: **Settings → Pages**.
2. Em **Build and deployment**, selecione **Deploy from a branch** → branch `main` → pasta `/ (root)` → **Save**.
3. Em poucos segundos, o site estará no ar em `https://paulo-psi.github.io/Tudo_Isso_e_fe/`.

> Se publicar a pasta em outro domínio mantendo o sufixo (ex.: `https://seudominio.com.br/Tudo_Isso_e_fe/`), atualize o Open Graph/Canonical rodando:
> `python scripts/set_base_url.py --url "https://seudominio.com.br/Tudo_Isso_e_fe/"`

---

## Modo B: Ativar Domínio Próprio no GitHub Pages (Ex.: `tudoissoefe.com.br`)

Quando o domínio próprio estiver registrado:

1. **Gere o arquivo `CNAME` e atualize as meta tags:**
   ```powershell
   python scripts/set_base_url.py --custom-domain tudoissoefe.com.br
   git add CNAME index.html
   git commit -m "chore: enable custom domain tudoissoefe.com.br"
   git push
   ```
2. **Adicione o domínio no GitHub primeiro (proteção anti-takeover):** em **Settings → Pages → Custom domain**, informe `tudoissoefe.com.br` e salve.
3. **Configure os registros DNS oficiais no seu provedor (Porkbun / Registro.br / Cloudflare):**

   | Tipo | Host / Nome | Valor / Destino |
   | :--- | :--- | :--- |
   | `A` | `@` | `185.199.108.153` |
   | `A` | `@` | `185.199.109.153` |
   | `A` | `@` | `185.199.110.153` |
   | `A` | `@` | `185.199.111.153` |
   | `AAAA` | `@` | `2606:50c0:8000::153` |
   | `AAAA` | `@` | `2606:50c0:8001::153` |
   | `AAAA` | `@` | `2606:50c0:8002::153` |
   | `AAAA` | `@` | `2606:50c0:8003::153` |
   | `CNAME` | `www` | `paulo-psi.github.io` |

   *(Nunca aponte `CNAME` de `www` para o domínio raiz `@` nem use registros wildcard `*.`.)*

4. **Valide a propagação DNS no Windows (PowerShell):**
   ```powershell
   Resolve-DnsName tudoissoefe.com.br -Type A -Server 1.1.1.1
   Resolve-DnsName www.tudoissoefe.com.br -Type CNAME -Server 1.1.1.1
   ```
5. **Ative HTTPS:** após a propagação (até 24h), marque **Enforce HTTPS** em **Settings → Pages**.

---

## Pontos de Personalização Opcional em `index.html`

- **Formulário de Degustação (Formspree):** substitua `SEU_FORM_ID` no atributo `action` de `#sample-form` e altere `data-formspree-configured="false"` para `"true"`. Enquanto estiver como `"false"`, o formulário redireciona amigavelmente para o WhatsApp da pré-venda.
- **Foto do Autor:** salve a fotografia em `assets/autor.webp` e substitua o `<svg>` dentro de `.author-portrait` por `<img src="./assets/autor.webp" alt="Edgar Cavalli Junior" width="320" height="400" loading="lazy">`.
- **Endossos Reais:** substitua os 3 blocos `[PLACEHOLDER — Endosso Real #1..3]` em `#endossos-titulo` pelos depoimentos definitivos.
