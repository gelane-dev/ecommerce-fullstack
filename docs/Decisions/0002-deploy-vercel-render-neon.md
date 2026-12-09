# 0002 — Deploy em Vercel, Render e Neon

- **Data:** 2026-12-08
- **Status:** Aceita

## Contexto
O projeto precisa de uma demonstração publicada sem custo. São três partes: SPA estática (Vite), API FastAPI empacotada em Docker e banco PostgreSQL.

## Decisão
- Frontend na **Vercel** (`frontend/vercel.json` redireciona as rotas da SPA para `index.html`).
- API no **Render**, plano free, a partir do `backend/Dockerfile` (`render.yaml` na raiz).
- Banco no **Neon** (Postgres gerenciado, plano free sem expiração).
- A API lê `DATABASE_URL` e `CORS_ORIGINS` do ambiente; sem elas, mantém a configuração local (`DB_*` e origens `localhost:5173`).

## Alternativas consideradas
- Postgres do próprio Render — o banco do plano free expira.
- Railway / Fly.io — sem plano gratuito permanente para contas novas.

## Consequências
- A API hiberna após um período sem acesso; a primeira requisição depois disso é lenta.
- O Neon suspende o banco ocioso; o engine usa `pool_pre_ping` para descartar conexões mortas.
- As migrações rodam a cada início do container (`alembic upgrade head`).
- Passo a passo em [Setup](../Setup.md#deploy-vercel--render--neon).
