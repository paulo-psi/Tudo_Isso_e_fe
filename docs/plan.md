# Landing Page de Pré-Venda — *"Tudo isso é fé!"* Implementation Plan

> **For agentic workers:** Execute ONLY after explicit user approval (Trava Absoluta de Planos). Use `executing-plans` (inline sequential) or `/swarm` (`workspace: "share"`) / `invoke_subagent` (`TypeName: "self"`, `Workspace: "share"`), plus `revisor-qualidade` (`/revisar`) as the final quality gate. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Construir um repositório limpo, minimalista, acessível (WCAG AAA) e de altíssima conversão em `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe` para a pré-venda oficial do livro *"Tudo isso é fé! A história do Terreiro de Umbanda do Pai Maneco"* (Edgar Cavalli Junior, Editora Mironga), pronto para publicação imediata no GitHub Pages sob a URL **`https://paulo-psi.github.io/Tudo_Isso_e_fe/`** (com suporte dual pronto para eventual domínio próprio `tudoissoefe.com.br`).

**Architecture:** Aplicação web estática zero-framework baseada em HTML5 semântico (`index.html`), CSS3 modular com Custom Properties e tipografia fluida `clamp()` (`styles.css`), e micro-script Vanilla JS inline/leve (< 3 KB, zero dependências externas) dedicado exclusivamente à seleção interativa das 5 opções reais de apoio, cópia do PIX BRCode oficial em 1 clique no mobile, geração dinâmica do deep-link de WhatsApp (`41 98436-5153`) e proteção graciosa do formulário Formspree.

**Tech Stack:** HTML5 Semântico, CSS3 Custom Properties (`:root`, Grid/Flexbox, `clamp()`, 3D CSS Transforms), Vanilla JS ES6+, Google Fonts (`Lora` + `Plus Jakarta Sans`), Schema.org JSON-LD (`Book`), Python 3.11 + Pillow/OpenCV (otimização de assets WebP) e Playwright + Pytest (auditoria multi-viewport e WCAG).

**Spec:** Requisitos consolidados do briefing CRO/GitHub Pages + decisões travadas no *Understanding Lock* desta sessão (`A1`–`A5`).

---

## Global Constraints

- **Novo Repositório Isolado (`Tudo_Isso_e_fe`):** Todo código será criado em `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe` via `scaffold_project.py` e registrado em `C:\Users\Paulo\Antigravity\INDEX.md`, espelhando o sufixo exato da URL final **`/Tudo_Isso_e_fe`** (ex.: `https://paulo-psi.github.io/Tudo_Isso_e_fe/`).
- **Compatibilidade Estrita com Subpath `/Tudo_Isso_e_fe/` (Zero Caminhos Raiz `/`):** Todos os links de folhas de estilo e imagens (`./styles.css`, `./assets/capa.webp`, `./assets/qrcode-pix.png`, `./assets/editora-mironga.webp`) devem usar caminhos estritamente relativos (`./`), garantindo funcionamento idêntico em `https://paulo-psi.github.io/Tudo_Isso_e_fe/`, em subpasta de qualquer outro domínio (`https://<dominio>/Tudo_Isso_e_fe/`) ou em domínio raiz futuro.
- **Fidelidade Literal (*Verbatim First*):** Título, subtítulo, autor, selo `Editora Mironga`, prazo (`março de 2027, em grande festa de lançamento`), observação de frete, telefone (`41 98436-5153`), payload PIX (`129` caracteres, CRC `2E7E`) e as 5 faixas de apoio (`R$ 57` a `R$ 280`) devem reproduzir literalmente o cartaz oficial, sem invenções.
- **Zero Links de Fuga:** Proibido menu de navegação superior (`<nav>` no topo) ou links externos que desviem o visitante da conversão principal.
- **Performance & Leveza:** Zero frameworks/bibliotecas JS externas; imagem principal otimizada em `assets/capa.webp` (com fallback `.jpg`); meta Lighthouse Performance `>= 98` e CLS `0`.
- **Acessibilidade Comprovada:** Contraste mínimo WCAG AAA (`>= 7:1`) para `--text-primary` e mínimo WCAG AA (`>= 4.5:1`, alcançando AAA `>= 8.3:1` na paleta extraída) para `--text-secondary` e botões CTA; alvos táteis `>= 44px`; respeito a `prefers-reduced-motion`.
- **Anti-Slop Editorial:** Proibidos depoimentos fictícios; os 3 espaços de prova social e a foto do autor devem utilizar marcações editoriais claras (`[PLACEHOLDER]`) e SVG inline (zero `<img src="">` fantasma) até o envio dos definitivos.

## Review Focus

1. **Integridade Byte-a-Byte do PIX BRCode (`129 chars`):** Qualquer trim incorreto, quebra de linha ou alteração de caractere no payload EMV invalida o pagamento nos aplicativos bancários; um teste automatizado deve revalidar o prefixo `000201`, chave `+5541984365153`, beneficiário `EDGAR CAVALLI JUNIOR`, tamanho `129` e sufixo CRC16 `63042E7E`.
2. **Falha da Clipboard API em WebViews (Instagram/Facebook in-app browsers):** Quando `navigator.clipboard.writeText` falhar ou for bloqueado, o botão *"Copiar código PIX"* deve acionar fallback `execCommand('copy')` e revelar/selecionar o campo `<input readonly>` para cópia manual imediata sem quebrar a compra mobile.
3. **Regras Específicas de Retirada vs. Correios por Faixa de Apoio:** O combo de `R$ 150` é exclusivo para retirada na festa de lançamento e as demais opções cobram frete à parte se enviadas pelos Correios; a mensagem dinâmica de WhatsApp deve refletir a regra exata da opção selecionada.
4. **Interceptação Segura de Placeholder Formspree:** Enquanto o ID real do Formspree (`data-formspree-configured="false"`) não for substituído pelo usuário, submeter o e-mail de degustação não pode levar a uma tela de erro 404 externa — deve exibir feedback amigável in-page oferecendo solicitação em 1 clique via WhatsApp.
5. **Estouro Horizontal em `375px` (Mobile):** Strings longas (código PIX EMV, URLs JSON-LD, preços) e mockup 3D com `box-shadow` não podem gerar `document.documentElement.scrollWidth > window.innerWidth` em telas `375×812`.
6. **Quebra de Ativos ou Redirect `301` Indevido sob o Sufixo `/Tudo_Isso_e_fe/`:** (a) Qualquer ativo referenciado com `/` inicial (`/assets/...`) retorna `404` quando publicado em `https://paulo-psi.github.io/Tudo_Isso_e_fe/`; (b) no GitHub Pages, manter um arquivo `CNAME` ativo na raiz apontando para um domínio ainda não registrado/apontado força redirect `HTTP 301` e tira `paulo-psi.github.io/Tudo_Isso_e_fe` do ar (`NXDOMAIN`). O modo padrão virá calibrado para `https://paulo-psi.github.io/Tudo_Isso_e_fe/` com `CNAME.custom-domain` pronto para ativação em 1 comando quando desejado.

---

## Step 1: Extração Visual, Dados Reais & Design System (Documentação de Referência)

````carousel
![Mockup Oficial — Livro e Caneca "Tudo isso é fé!"](C:/Users/Paulo/.gemini/antigravity/brain/e9ee46a1-0cb9-40c2-81b2-61058d96ba50/.user_uploaded/media_1797084599664_bfc48a06.jpg)
<!-- slide -->
![Cartaz Oficial de Pré-Venda — Editora Mironga](C:/Users/Paulo/.gemini/antigravity/brain/e9ee46a1-0cb9-40c2-81b2-61058d96ba50/.user_uploaded/media_1797084615472_62dc62fc.jpg)
````

### 1.1. Dados Extraídos Literalmente das Artes
- **Título Exato:** *Tudo isso é fé!*
- **Subtítulo Exato:** *A história do Terreiro de Umbanda do Pai Maneco*
- **Autor:** *Edgar Cavalli Junior*
- **Editora / Chancela:** *Editora Mironga* (logotipo superior: mão empunhando chave antiga, pena/tesoura e caveira estilizada)
- **Status & Previsão Oficial:** *PRÉ-VENDA — Entrega prevista: março de 2027, em grande festa de lançamento!!!*
- **5 Opções Oficiais de Apoio:**
  1. **`R$ 57`** — Livro autografado (retirada na festa de lançamento ou envio pelo correio)
  2. **`R$ 110`** — 1 livro autografado + 1 caneca
  3. **`R$ 110`** — 2 livros autografados
  4. **`R$ 150`** — Combo 2 livros autografados + 1 caneca *(somente na festa de lançamento)*
  5. **`R$ 280`** — 2 livros autografados + caneca na festa e nome na lista de agradecimentos
  - *Nota de envio:* `*Para envio, serão cobrados os valores do correio.`
- **Canal de Pagamento & Comprovante Extraído:**
  - **PIX Oficial Decodificado do QR Code (BRCode EMV, 129 chars):** Chave `+5541984365153` • Beneficiário `EDGAR CAVALLI JUNIOR` (CRC16 `63042E7E`).
  - **WhatsApp de Comprovante e Contato:** `41 98436-5153` (*"Pague no QR ao lado e envie o comprovante de pagamento para 41 98436-5153, com seus dados de contato e sua opção de apoio."*).
- **Elementos Visuais e Temáticos:** Capa clara com textura de gravura/xilogravura cinza-quente e silhuetas de entidades da Umbanda na base (destaque para Seu Zé Pelintra de chapéu e traje listrado e demais guias espirituais), lettering caligráfico autoral em vermelho-carmesim vibrante, caneca oficial em porcelana branca com a mesma estampa, guia de búzios naturais sobre madeira quente e iluminação solar acolhedora.

### 1.2. Estratégia de URL & Domínio (Sufixo Obrigatório `/Tudo_Isso_e_fe` + Opções Customizadas)

> [!WARNING]
> **Fato Técnico Crítico do GitHub Pages (Proteção contra Site Fora do Ar):** Se um arquivo chamado exatamente `CNAME` existir na raiz do repositório `paulo-psi/Tudo_Isso_e_fe` apontando para um domínio ainda não registrado no Registro.br/Porkbun, o GitHub Pages **redireciona automaticamente (`HTTP 301`)** todos os acessos de `https://paulo-psi.github.io/Tudo_Isso_e_fe/` para o domínio não registrado, causando erro de DNS no navegador do leitor.

Por isso, o projeto operará em **Arquitetura Dual-URL**:
1. **URL Oficial Imediata (Ativa por Padrão — Sufixo `Tudo_Isso_e_fe`):**
   - **`https://paulo-psi.github.io/Tudo_Isso_e_fe/`** *(funciona gratuitamente no minuto zero após o push, com `og:image` absoluta `https://paulo-psi.github.io/Tudo_Isso_e_fe/assets/og-share.jpg` renderizando miniatura perfeita no WhatsApp, Instagram e LinkedIn, e compatível também como subpasta `https://<qualquer-dominio>/Tudo_Isso_e_fe/`)*.
2. **3 Sugestões de Domínio Próprio Futuro (Verificados sem `NS` ativo em `1.1.1.1`):**
   - **`tudoissoefe.com.br`** / `tudoissoefe.com` *(opção recomendada caso decidam registrar domínio próprio depois; entregue pré-configurada em `CNAME.custom-domain` + script `scripts/set_base_url.py` para ativar `CNAME` e atualizar meta tags em 1 comando)*.
   - **`livrotudoissoefe.com.br`** / `livrotudoissoefe.com`
   - **`livropaimaneco.com.br`** / `livropaimaneco.com`

### 1.3. Design System — Paleta HEX Extraída & Auditoria Matemática WCAG 2.2

> [!IMPORTANT]
> **Protocolo de Amostra Estética:** Todos os códigos abaixo foram amostrados diretamente dos pixels das duas artes anexadas via OpenCV e auditados pela fórmula oficial de luminância relativa da W3C/WCAG 2.2. Todas as combinações atingem nível **WCAG AAA**.

| Token CSS | Código HEX | Origem na Arte & Papel na Interface | Contraste Auditado |
| :--- | :---: | :--- | :---: |
| `--bg-primary` | `#FFFDF1` | Marfim Editorial Iluminado (superfície do card de apoios do cartaz). Fundo principal limpo e respiro de leitura. | Base clara primária |
| `--bg-secondary` | `#F8EBDB` | Pergaminho Âmbar Suave (bloco inferior e base quente do cartaz). Superfície de seções alternadas, cards de destaque e caixa PIX. | Base secundária quente |
| `--bg-hero-wash` | `#FEF1E0` | Creme Solar (topo do cartaz oficial). Difusão suave de luz no topo da Hero Section (`linear-gradient(180deg, #FEF1E0 0%, #FFFDF1 100%)`). | Base hero editorial |
| `--text-primary` | `#0B0903` | Nanquim Ébano Quente (subtítulo e selo Editora Mironga). Títulos, corpo principal e preços. | **`19.51:1`** em `#FFFDF1` (AAA)<br>**`16.97:1`** em `#F8EBDB` (AAA) |
| `--text-secondary` | `#4A3F3A` | Grafite Xilogravura (derivado das silhuetas `#7A6D68` da capa calibrado para leitura). Subtítulos, legendas e metadados. | **`9.97:1`** em `#FFFDF1` (AAA)<br>**`8.67:1`** em `#F8EBDB` (AAA) |
| `--accent-cta` | `#871419` | Carmesim Fé (mediana exata da caligrafia *"Tudo isso é fé!"* e *"PRÉ-VENDA"*). Botões CTA primários, selos ativos e destaques. | **`9.79:1`** c/ `#FFFFFF` (AAA)<br>**`9.59:1`** c/ `#FFFDF1` (AAA) |
| `--accent-cta-hover` | `#680E12` | Carmesim Profundo para estado `:hover` / `:focus-visible` dos botões CTA e borda de seleção ativa. | **`11.98:1`** c/ `#FFFFFF` (AAA) |
| `--border-subtle` | `#DFCBB5` | Fio Editorial Sépia (divisórias finas de `1px` inspiradas nas linhas internas do quadro de opções de apoio). | Divisória estrutural |

### 1.4. Dupla Tipográfica (Google Fonts)
- **Títulos & Citações (`--font-heading`):** **`Lora`** (`weights: 600, 700` + `italic`, fallback: `Georgia, "Times New Roman", serif`). Serifa literária contemporânea com raízes caligráficas que espelha a serifa clássica do logotipo *Editora Mironga* e confere peso historiográfico sem competir com o lettering manuscrito presente na foto da capa.
- **Corpo de Texto, Preços & CTAs (`--font-body`):** **`Plus Jakarta Sans`** (`weights: 400, 500, 600, 700`, fallback: `"Segoe UI", system-ui, sans-serif`). Sans-serif humanista cristalina que espelha a tipografia limpa do subtítulo da capa e da tabela de apoios do cartaz.

---

## Step 2: Síntese da Pesquisa Web (CRO Editorial 2026, Fatos Históricos & GitHub Pages)

1. **Fatos Históricos Verificados (`/browser` em `acervodigital.ufpr.br` e `paimaneco.org.br`):**
   - **Edgar Cavalli Junior:** Mestre em Ensino de História pela **UFPR** (2020), autor da dissertação *"Religião, racismo e estado: a umbanda e a construção da nação brasileira nos séculos XIX/XX"*, educador da rede pública estadual do Paraná e médium/pesquisador integrante da Equipe de Estudos Dirigidos do Terreiro do Pai Maneco há mais de 15 anos (com estudos e relatos publicados na casa desde 2010).
   - **Terreiro de Umbanda Pai Maneco (TPM):** Fundado em **2 de fevereiro de 1987** (Dia de Iemanjá) em Curitiba/PR por **Pai Fernando Guimarães** (1937–2012), sediado desde 1999 em Santa Cândida e hoje sob direção espiritual geral de **Mãe Lucilia de Iemanjá** — referência nacional da *"Umbanda pés no chão"*. (Em março de 2027, data da festa de lançamento do livro, a casa celebra o marco histórico de seus **40 anos**!).
   - **Editora Mironga:** Selo editorial independente de Curitiba inaugurado em julho de 2025, dedicado à cultura popular, saberes ancestrais e religiosidades afro-ameríndias.
2. **Arquitetura CRO Aplicada ao Fluxo Real PIX + Mobile:**
   - *Rule of One* com zero links de fuga no cabeçalho.
   - Em dispositivos móveis (70%+ do tráfego social/WhatsApp), exibir apenas um QR Code cria barreira física de pagamento; a página resolve isso combinando **Seletor Clicável das 5 Recompensas -> PIX Copia e Cola em 1 clique + QR Code para Desktop -> Botão WhatsApp pré-preenchido com a recompensa escolhida**.
3. **DNS & HTTPS GitHub Pages (Especificação Vigente):**
   - Apex `@` (`tudoissoefe.com.br`): 4 registros `A` (`185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`) + 4 registros `AAAA` (`2606:50c0:8000::153` a `2606:50c0:8003::153`).
   - Subdomínio `www`: registro `CNAME` apontando para `<usuario>.github.io` (jamais para o apex), salvando o domínio em `Settings > Pages` antes do apontamento DNS e marcando `Enforce HTTPS`.

---

## Mapa da Arquitetura de Arquivos (`C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe`)

```mermaid
flowchart TD
    Root["Tudo_Isso_e_fe/ (Publicação em .../Tudo_Isso_e_fe/)"] --> HTML["index.html (Paths relativos ./ + SEO/OG apontando p/ .../Tudo_Isso_e_fe/)"]
    Root --> CSS["styles.css (Tokens :root AAA + Fluid Clamp + Hover 3D + Mobile-First)"]
    Root --> CNAME["CNAME.custom-domain (Template seguro p/ tudoissoefe.com.br sem quebrar subpath)"]
    Root --> NJ[".nojekyll (Bypass Jekyll p/ deploy instantâneo)"]
    Root --> README["README.md (Deploy imediato em .../Tudo_Isso_e_fe/ + Guia DNS Customizado)"]
    Root --> Scripts["scripts/ (prepare_assets.py + set_base_url.py)"]
    Root --> Assets["assets/"]
    Assets --> Capa["capa.webp + capa.jpg (Mockup Livro + Caneca otimizado)"]
    Assets --> QR["qrcode-pix.png (Recorte nítido lossless do QR oficial)"]
    Assets --> Logo["editora-mironga.webp (Selo oficial recortado do topo do cartaz)"]
    Assets --> OG["og-share.jpg (1200x630 para WhatsApp / LinkedIn)"]
    Root --> Docs["docs/ (brief.md, plan.md, log.md, adr/)"]
    Root --> Tests["tests/verify_landing_page.py (Playwright servindo rota /Tudo_Isso_e_fe/)"]
```

---

## Proposed Changes & Tasks

### Task 1: Scaffolding do Novo Projeto (`Tudo_Isso_e_fe`) & Pipeline Determinístico de Assets

**Files:**
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\` (via `scaffold_project.py`)
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\docs\plan.md`
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\scripts\prepare_assets.py`
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\assets\capa.webp`
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\assets\capa.jpg`
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\assets\qrcode-pix.png`
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\assets\editora-mironga.webp`
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\assets\og-share.jpg`
- Modify: `C:\Users\Paulo\Antigravity\INDEX.md` (atualizado pelo `scaffold_project.py`)

**Interfaces:**
- Consumes: Imagens originais em `.user_uploaded/media_1797084599664_bfc48a06.jpg` (`1024×819`) e `.user_uploaded/media_1797084615472_62dc62fc.jpg` (`682×1024`).
- Produces: Árvore governada `Tudo_Isso_e_fe` e ativos visuais em `assets/` com fidelidade 100% intacta (*Verbatim First*), sem recriação generativa.

- [ ] **Step 1: Inicializar projeto dedicado na Governança V5.0 com nome exato `Tudo_Isso_e_fe`**
  Executar `python "C:\Users\Paulo\.gemini\config\skills\novo-projeto\scripts\scaffold_project.py" --name "Tudo_Isso_e_fe" --archetype "software-app" --goal "Landing page minimalista de alta conversão para pré-venda do livro Tudo isso é fé! (Edgar Cavalli Junior, Editora Mironga) pronta para GitHub Pages (/Tudo_Isso_e_fe)" --stack "HTML5, CSS3, Vanilla JS, GitHub Pages"` e copiar este plano aprovado para `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\docs\plan.md`.

- [ ] **Step 2: Escrever e executar `scripts/prepare_assets.py` para geração lossless/otimizada dos ativos**
  Sem alterar cores ou arte original:
  - Converter `media_1797084599664_bfc48a06.jpg` em `assets/capa.webp` (`quality=86`, meta `< 110 KB`) e `assets/capa.jpg` (`quality=88`).
  - Recortar com margem limpa o QR Code oficial do canto inferior direito de `media_1797084615472_62dc62fc.jpg` em `assets/qrcode-pix.png` e revalidar com `cv2.QRCodeDetector()` que o PNG recortado decodifica exatamente os mesmos `129` caracteres do PIX original.
  - Recortar o emblema superior da `Editora Mironga` em `assets/editora-mironga.webp`.
  - Gerar `assets/og-share.jpg` (`1200×630`) compondo a arte oficial sobre fundo `#FEF1E0` para preview rico no WhatsApp e LinkedIn.
  - Salvar cópias das 2 artes brutas originais em `assets/originais/` para preservação documental.

- [ ] **Step 3: Verificar integridade dos ativos gerados**
  Run: `python -B scripts/prepare_assets.py --verify`
  Expected: `PASS: capa.webp (<120KB), qrcode-pix.png decoded (129 chars, CRC 2E7E), og-share.jpg (1200x630)`.

---

### Task 2: Design System Modular, Tipografia Fluida e Efeito Hover 3D (`styles.css`)

**Files:**
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\styles.css`

**Interfaces:**
- Consumes: Tokens HEX validados no Step 1.3 e diretrizes recuperadas via `npx.cmd -y modern-web-guidance@latest`.
- Produces: Folha de estilos `styles.css` autônoma, mobile-first, sem frameworks pesados, consumida por `index.html`.

- [ ] **Step 1: Consultar `modern-web-guidance` para padrões modernos de CSS, formulários e performance**
  Run: `npx.cmd -y modern-web-guidance@latest search "responsive fluid typography"` e `"accessible form validation"` / `retrieve` dos guias aplicáveis.

- [ ] **Step 2: Implementar `styles.css` modular com variáveis `:root`, layout editorial e micro-interações**
  Estruturar em camadas claras:
  1. **Tokens `:root`:** `--bg-primary: #FFFDF1`, `--bg-secondary: #F8EBDB`, `--bg-hero-wash: #FEF1E0`, `--text-primary: #0B0903`, `--text-secondary: #4A3F3A`, `--accent-cta: #871419`, `--accent-cta-hover: #680E12`, `--border-subtle: #DFCBB5`, `--font-heading`, `--font-body`, escalas de espaçamento e sombras em camadas (`--shadow-book`).
  2. **Reset & Base Tipográfica Fluida (`clamp()`):**
     - `h1`: `clamp(2.25rem, 4.2vw + 1rem, 3.85rem)` (`line-height: 1.08`, `letter-spacing: -0.02em`)
     - `h2`: `clamp(1.75rem, 2.5vw + 0.9rem, 2.6rem)`
     - `body`: `clamp(1.05rem, 0.35vw + 0.98rem, 1.18rem)` (`line-height: 1.68`)
  3. **Hero Assimétrica & Mockup 3D Sutil:** Grid `1.08fr 0.92fr` no desktop (`>= 960px`), coluna única com ordem visual otimizada no mobile; moldura `.hero-book-stage` com `box-shadow` realista multicamada e transição suave `:hover` (`transform: perspective(1100px) rotateY(-3.5deg) rotateX(1.5deg) translateY(-4px)`) desativada automaticamente sob `@media (prefers-reduced-motion: reduce)`.
  4. **Grid Editorial dos 4 Pilares + Seletor Interativo das 5 Opções de Apoio:** Cards selecionáveis estilo rádio acessível (`.tier-card[aria-checked="true"]` com borda `2px solid var(--accent-cta)` e fundo `#FFFDF1`), preços com `white-space: nowrap`, painel lateral/inferior unificado de **Pagamento PIX (Copia e Cola + QR Code + Botão WhatsApp 44px+)**.
  5. **Seções Degustação (Form Único), Endossos (Blockquotes Serifados), Autor, CTA Final e Barra Mobile Discreta:** Botões com `min-height: 48px`, `:focus-visible` nítido (`3px solid #871419`, `outline-offset: 3px`) e zero `overflow-x`.

---

### Task 3: Arquitetura HTML5 Semântica, Copywriting Histórico, SEO/JSON-LD e Fluxo PIX/WhatsApp (`index.html`)

**Files:**
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\index.html`

**Interfaces:**
- Consumes: `./styles.css`, ativos relativos `./assets/*` e payload PIX EMV oficial.
- Produces: Página completa 100% compatível com subpath `/Tudo_Isso_e_fe/`, com `data-component-id` em todas as seções, Open Graph para WhatsApp/LinkedIn, JSON-LD `@type: "Book"` e micro-JS de conversão.

- [ ] **Step 1: Estruturar `<head>` completo para Performance >= 98, Subpath `/Tudo_Isso_e_fe/` e Compartilhamento Social**
  - `lang="pt-BR"`, `charset="UTF-8"`, `viewport`, `<title>Tudo isso é fé! — A história do Terreiro de Umbanda do Pai Maneco | Pré-Venda Oficial</title>`.
  - Referências locais estritamente relativas (`href="./styles.css"` e imagens `./assets/...`) para funcionar em qualquer domínio cujo caminho termine em `/Tudo_Isso_e_fe/` (como `https://paulo-psi.github.io/Tudo_Isso_e_fe/`).
  - `meta description`, `link rel="canonical" href="https://paulo-psi.github.io/Tudo_Isso_e_fe/"`, Open Graph (`og:title`, `og:description`, `og:url` em `https://paulo-psi.github.io/Tudo_Isso_e_fe/`, `og:image` apontando para `https://paulo-psi.github.io/Tudo_Isso_e_fe/assets/og-share.jpg`, `og:type="book"`, `og:locale="pt_BR"`) e Twitter Card.
  - `preconnect` para `fonts.googleapis.com` e `fonts.gstatic.com` + folha `Lora` e `Plus Jakarta Sans` com `display=swap`.
  - Bloco `<script type="application/ld+json">` válido com `@type: "Book"` (`name`, `alternativeHeadline`, `url: "https://paulo-psi.github.io/Tudo_Isso_e_fe/"`, `image: "https://paulo-psi.github.io/Tudo_Isso_e_fe/assets/capa.jpg"`, `author` Edgar Cavalli Junior, `publisher` Editora Mironga, `inLanguage: "pt-BR"`, `bookEdition: "1ª edição (Pré-venda)"`, `offers` com `@type: "AggregateOffer"`, `lowPrice: "57.00"`, `highPrice: "280.00"`, `priceCurrency: "BRL"`, `availability: "https://schema.org/PreOrder"`).

- [ ] **Step 2: Implementar as 6 Seções Canônicas Semânticas (Zero Menu de Fuga no Topo)**
  1. **`data-component-id="hero-section"` (Acima da Dobra):**
     - Chancela discreta no topo da coluna esquerda (emblema `Editora Mironga` sem link externo + badge *"Pré-Venda Oficial • Entrega em Março de 2027"*).
     - Headline orientada à memória e transformação espiritual/histórica + título e subtítulo oficiais da obra.
     - CTA primário `#871419`: **"Garantir Meu Exemplar Autografado"** (rola suavemente para `#apoiar`) + micro-prova social abaixo (*"Exemplares autografados por Edgar Cavalli Junior • Retirada na grande festa de lançamento (março/2027) ou envio pelos Correios"*).
     - Coluna direita: `<picture>` com `assets/capa.webp` (`fallback` `assets/capa.jpg`, `width="1024" height="819"`, `fetchpriority="high"`, `alt` descritivo completo do livro e da caneca oficial).
  2. **`data-component-id="thesis-pillars"` (A Tese / O Que Você Vai Descobrir + Quadro Oficial de Pré-Venda `#apoiar`):**
     - Contextualização histórica fundamentada: os 40 anos de caminhada do Terreiro de Umbanda do Pai Maneco (fundado em 02/02/1987 em Curitiba por Pai Fernando Guimarães, hoje conduzido por Mãe Lucilia de Iemanjá) narrados sob o olhar rigoroso de historiador e vivência de médium da casa.
     - **4 Cards Editoriais:** *(1) Das Origens à Sede em Santa Cândida (1987–presente)*; *(2) A "Umbanda Pés no Chão" e o Legado de Pai Fernando*; *(3) Vozes do Terreiro: Guias, Giras, Caridade e Cotidiano*; *(4) Fé, Resistência e História Afro-Brasileira no Paraná*.
     - **Sub-bloco Âncora `#apoiar` (`data-component-id="preorder-tiers"`):** Seletor interativo das **5 Opções de Apoio literais do cartaz** (`R$ 57`, `R$ 110 Livro+Caneca`, `R$ 110 2 Livros`, `R$ 150 Combo Festa`, `R$ 280 Combo Festa + Nome nos Agradecimentos`), nota literal `*Para envio, serão cobrados os valores do correio.`, caixa **PIX Copia e Cola** (`129 chars` exatos) com confirmação visual *"Código PIX copiado!"*, imagem `assets/qrcode-pix.png` para quem estiver no computador e botão primário **"Enviar Comprovante e Opção no WhatsApp (41 98436-5153)"** com mensagem pré-preenchida contendo a faixa selecionada.
  3. **`data-component-id="free-sample"` (Degustação Gratuita — Lead Capture Minimalista):**
     - Oferta de baixo atrito: *"Quer ler um trecho antes e receber o convite da Grande Festa de Lançamento?"*
     - Formulário HTML5 nativo de campo único (`<input type="email" name="email" required autocomplete="email">`), preparado para Formspree (`action="https://formspree.io/f/SEU_FORM_ID"` + `data-formspree-id=""`) com validação acessível `aria-live="polite"` e contingência inteligente caso o endpoint ainda não tenha sido preenchido.
  4. **`data-component-id="social-proof"` (Prova Social / Endossos):**
     - Layout editorial para 3 citações de destaque com placeholders explicitamente identificados (`[PLACEHOLDER — Inserir citação e nome real #1]`, `#2`, `#3`) prontos para edição rápida em HTML puro.
  5. **`data-component-id="about-author"` (Sobre o Autor):**
     - Moldura limpa para foto do autor (SVG editorial inline com instrução `assets/autor.webp` — zero requisição fantasma) + biografia real verificada de **Edgar Cavalli Junior** (Mestre em Ensino de História pela UFPR com pesquisa sobre Umbanda no Brasil, professor da rede estadual do Paraná e médium/pesquisador do Terreiro do Pai Maneco há mais de 15 anos) + nota institucional da **Editora Mironga** (Curitiba/PR).
  6. **`data-component-id="final-cta-footer"` (CTA Final e Rodapé Minimalista):**
     - Chamada final destacando a oportunidade única da pré-venda (especialmente os exemplares autografados e a inclusão do nome na lista impressa de agradecimentos da 1ª edição) + botão CTA `#apoiar` e rodapé minimalista sem links de fuga.

---

### Task 4: Entregáveis de Publicação GitHub Pages (`/Tudo_Isso_e_fe`) & Alternador de Domínio (`CNAME.custom-domain`, `.nojekyll`, `scripts/set_base_url.py`, `README.md`)

**Files:**
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\.nojekyll`
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\CNAME.custom-domain`
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\scripts\set_base_url.py`
- Modify: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\README.md`

**Interfaces:**
- Consumes: URL padrão `https://paulo-psi.github.io/Tudo_Isso_e_fe/` (ou qualquer URL terminada em `/Tudo_Isso_e_fe/`) e especificações oficiais do GitHub Pages 2026.
- Produces: Deploy imediato funcional em `/Tudo_Isso_e_fe/` sem redirect `301` quebrado + migração de 1 comando caso um domínio próprio (`tudoissoefe.com.br` ou subpasta de domínio existente) seja ativado.

- [ ] **Step 1: Criar `.nojekyll`, `CNAME.custom-domain` e `scripts/set_base_url.py`**
  - `.nojekyll` vazio na raiz para servir ativos estáticos diretamente sem pipeline Jekyll.
  - `CNAME.custom-domain` contendo `tudoissoefe.com.br` (mantido desativado por padrão para que `https://paulo-psi.github.io/Tudo_Isso_e_fe/` opere imediatamente sem redirect `301` quebrado).
  - `scripts/set_base_url.py`: script CLI enxuto (`python scripts/set_base_url.py --url "https://paulo-psi.github.io/Tudo_Isso_e_fe/"` ou `--url "https://meudominio.com.br/Tudo_Isso_e_fe/"` ou `--custom-domain "tudoissoefe.com.br"`) que atualiza atomicamente `canonical`, `og:url`, `og:image`, JSON-LD e cria/remove o arquivo `CNAME` conforme o modo escolhido.

- [ ] **Step 2: Redigir `README.md` técnico cobrindo ambos os modos de publicação**
  Incluir:
  - **Modo A (Imediato & Gratuito — Sufixo `/Tudo_Isso_e_fe`):** Comandos `gh repo create paulo-psi/Tudo_Isso_e_fe --public --source=. --push` + ativação da branch `main / (root)` gerando `https://paulo-psi.github.io/Tudo_Isso_e_fe/` (ou upload em subpasta `/Tudo_Isso_e_fe/` de hospedagem própria).
  - **Modo B (Domínio Próprio Opcional no GitHub Pages):** Como rodar `python scripts/set_base_url.py --custom-domain tudoissoefe.com.br` para gerar o `CNAME`, tabela exata de DNS (4 IPs `A`: `185.199.108.153`..`111.153`; 4 IPs `AAAA`: `2606:50c0:8000::153`..`8003::153`; `CNAME` `www` -> `paulo-psi.github.io`), ordem anti-takeover, `Enforce HTTPS` e diagnóstico PowerShell `Resolve-DnsName`.
  - Guia rápido de onde substituir: (a) ID do Formspree, (b) foto oficial do autor, (c) os 3 endossos reais.

---

### Task 5: Verificação Automatizada Multi-Viewport sob Rota `/Tudo_Isso_e_fe/`, Linting & Revisão Clean-Slate

**Files:**
- Create: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\tests\verify_landing_page.py`
- Modify: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\docs\log.md`
- Modify: `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\CHANGELOG.md`

**Interfaces:**
- Consumes: `index.html`, `styles.css`, `CNAME.custom-domain`, `scripts/set_base_url.py`, `README.md`, `assets/*`.
- Produces: Laudo empírico `PASS` servindo exatamente sob `/Tudo_Isso_e_fe/` em 3 viewports + auditoria `revisor-qualidade`.

- [ ] **Step 1: Escrever suíte `tests/verify_landing_page.py` (Pytest + Playwright montado em `/Tudo_Isso_e_fe/`)**
  Cobrir determinísticamente:
  - Existência e validade de `.nojekyll`, `CNAME.custom-domain`, `scripts/set_base_url.py`, `assets/capa.webp` e `assets/qrcode-pix.png` (garantindo que nenhum ativo no HTML/CSS comece com `/` absoluto que quebraria o subpath `/Tudo_Isso_e_fe/`).
  - Re-decodificação via OpenCV de `assets/qrcode-pix.png` batendo `100%` com a string PIX Copia e Cola (`129 chars`, `63042E7E`) do HTML/JS.
  - Validação de JSON-LD `@type == "Book"`, meta tags Open Graph com sufixo `/Tudo_Isso_e_fe/`, ausência de `<nav>`/links externos de fuga no topo e ausência de `<img src="">`.
  - Sonda Playwright local montando o diretório sob **`http://127.0.0.1:<port>/Tudo_Isso_e_fe/`** (simulando exatamente o subpath do GitHub Pages!) em **Desktop `1440×900`**, **Notebook `1366×768`** e **Mobile `375×812`**:
    - Zero erros de console/página e zero requests HTTP `>= 400` sob `/Tudo_Isso_e_fe/`.
    - Zero overflow horizontal (`scrollWidth <= innerWidth`) nos 3 viewports.
    - Clique em cada uma das 5 opções de apoio atualizando `aria-checked="true"` e o link `wa.me/5541984365153` com o valor/regra correspondentes.
    - Clique no botão *"Copiar código PIX"* copiando exatamente os 129 caracteres e exibindo confirmação visual.
    - Submissão do formulário de degustação sem ID Formspree acionando o fallback amigável in-page (sem erro 404).
    - Captura de screenshots nos 3 viewports em diretório temporário (`tempfile.gettempdir()`) para inspeção multimodal via `read_file`.

- [ ] **Step 2: Executar bateria de testes, linter estático e inspeção multimodal**
  Run:
  ```powershell
  pytest tests/verify_landing_page.py -v
  npx.cmd impeccable detect index.html styles.css
  ```
  Expected: `100% PASS`, zero bloqueios críticos e screenshots inspecionados visualmente.

- [ ] **Step 3: Auditoria independente (`revisor-qualidade`) + Handoff e Commit Git**
  Acionar `invoke_subagent(TypeName="revisor-qualidade", Model="pro")`, aplicar eventuais ajustes finos, atualizar `docs/log.md` e `CHANGELOG.md` e realizar commit Git limpo no repositório `Tudo_Isso_e_fe`.

---

## Verification Plan

### Automated Tests
- `python -B scripts/prepare_assets.py --verify` (validação de peso WebP, dimensões Open Graph e integridade CRC16 do QR Code PIX recortado).
- `pytest tests/verify_landing_page.py -v` (testes E2E Playwright servindo a aplicação em `http://127.0.0.1:<port>/Tudo_Isso_e_fe/` nos viewports `1440×900`, `1366×768` e `375×812`).
- `npx.cmd impeccable detect index.html styles.css` (auditoria determinística de qualidade UI/CSS).

### Manual Verification
1. Abrir a página servida sob `/Tudo_Isso_e_fe/` (e também direto via `C:\Users\Paulo\Antigravity\Tudo_Isso_e_fe\index.html`) em desktop e mobile (`375px`), verificando a estética editorial Marfim/Pergaminho/Carmesim e o hover 3D suave sobre a foto do livro + caneca.
2. Testar a troca entre as 5 opções de apoio (`R$ 57` a `R$ 280`), clicar em **"Copiar código PIX"** (conferindo se cola o BRCode de `EDGAR CAVALLI JUNIOR` no bloco de notas/app do banco) e clicar no botão do **WhatsApp (`41 98436-5153`)** para validar a mensagem automática.
3. Revisar os textos históricos e os 3 blocos demarcados de endossos antes do `git push` para `https://github.com/paulo-psi/Tudo_Isso_e_fe` (`https://paulo-psi.github.io/Tudo_Isso_e_fe/`).
