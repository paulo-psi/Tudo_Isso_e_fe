# Governança do Workspace: Tudo_Isso_e_fe

## 1. Visão Geral
- **Objetivo:** Landing page minimalista de alta conversão para pré-venda do livro Tudo isso é fé! (Edgar Cavalli Junior, Editora Mironga) pronta para GitHub Pages (/Tudo_Isso_e_fe)
- **Arquétipo:** `software-app`
- **Stack / Ferramentas:** HTML5, CSS3, Vanilla JS, GitHub Pages
- **Data de Criação:** 2026-12-12

## 2. Fontes da Verdade (Caminhos Relativos)
- **Estado Atual e Handoff Rápido:** [`./docs/log.md`](./docs/log.md) (leia o topo ao iniciar qualquer sessão)
- **Visão e Escopo:** [`./docs/brief.md`](./docs/brief.md)
- **Plano de Execução:** [`./docs/plan.md`](./docs/plan.md)
- **Ledger de Requisitos (Pedidos e Aceite):** [`./docs/requirements_ledger.json`](./docs/requirements_ledger.json)
- **Decisões de Arquitetura (ADRs):** [`./docs/adr/`](./docs/adr/)
- **Histórico de Versões:** [`./CHANGELOG.md`](./CHANGELOG.md)

## 3. Regras Operacionais do Projeto
- **Caminhos Relativos:** Use sempre caminhos relativos à raiz deste projeto (`./src/`, `./docs/`).
- **Backups Locais:** Antes de alterações destrutivas em arquivos críticos, salve cópia datada em `./_backup/` (ignorado pelo Git).
- **Fechamento de Ciclo:** Ao concluir um marco ou antes de encerrar a sessão, execute `/salvar-checkpoint` para atualizar o `Handoff Rápido` em `./docs/log.md` e realizar commit seguro.
