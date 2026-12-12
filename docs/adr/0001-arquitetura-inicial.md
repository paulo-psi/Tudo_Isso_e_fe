# ADR 0001: Estrutura e Arquitetura Inicial do Projeto

- **Data:** 2026-12-12
- **Status:** Aceito

## Contexto
O projeto **Tudo_Isso_e_fe** foi iniciado com o objetivo: *Landing page minimalista de alta conversão para pré-venda do livro Tudo isso é fé! (Edgar Cavalli Junior, Editora Mironga) pronta para GitHub Pages (/Tudo_Isso_e_fe)*.

## Decisão
Adotar o arquétipo `software-app` dentro do padrão Governança V4.5 do Antigravity 2.0, utilizando a stack `HTML5, CSS3, Vanilla JS, GitHub Pages`.

## Consequências
- Memória persistente concentrada em `./docs/log.md` (seção Handoff Rápido).
- Snapshots locais isolados em `./_backup/` (fora do controle de versão Git).
