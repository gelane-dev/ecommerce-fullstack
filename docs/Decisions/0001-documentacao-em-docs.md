# 0001 — Documentação técnica em `docs/`

- **Data:** 2026-10-29
- **Status:** Aceita

## Contexto
O projeto só tinha o `README.md`, que mistura apresentação, instalação e detalhes técnicos. Era preciso um lugar curto e navegável para arquitetura, API, banco e setup.

## Decisão
Concentrar a documentação técnica em `docs/`, com [Home](../Home.md) como ponto de entrada e links Markdown padrão (`[API](API.md)`), que o GitHub renderiza.

## Alternativas consideradas
- Só o `README.md` — cresce demais e mistura públicos diferentes.
- Wiki do GitHub — fica fora do repositório e não acompanha as mudanças de código.

## Consequências
- Mudanças relevantes de arquitetura, API, banco ou setup devem atualizar a nota correspondente.
