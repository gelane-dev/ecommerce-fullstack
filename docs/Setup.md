# Setup local

Voltar: [Home](Home.md) · Ver também: [Database](Database.md), [Architecture](Architecture.md)

Instruções passo a passo estão no `README.md` da raiz. Aqui fica o resumo.

## Requisitos

- Python (Dockerfile usa 3.13), Node.js + npm, PostgreSQL local ou Docker.
- Credenciais Cloudinary apenas para upload de imagem.

## Variáveis de ambiente (`backend/.env`)

Copie `backend/.env.example` para `backend/.env` e preencha. **Nunca** copie valores reais para a documentação ou para commits.

| Variável | Uso |
|----------|-----|
| `DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_PORT` | Montam a URL do banco quando `DATABASE_URL` não está definida |
| `DATABASE_URL` | Opcional. URL completa do banco (usada no deploy com Neon); tem prioridade sobre `DB_*`. `postgres://`/`postgresql://` viram `postgresql+psycopg2://` |
| `CORS_ORIGINS` | Opcional. Origens liberadas, separadas por vírgula; padrão `http://localhost:5173,http://127.0.0.1:5173` |
| `SECRET_KEY`, `ALGORITHM` | Assinatura JWT. `SECRET_KEY` é obrigatória: sem ela a API não inicia |
| `DATABASE_URL_TESTE` | Banco de testes; deve terminar em `_test` |
| `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY`, `CLOUDINARY_API_SECRET` | Upload de imagens |

Frontend: `VITE_API_URL` opcional (padrão `http://localhost:8001`).

## Backend

```bash
cd backend
python -m venv .venv          # ou reutilize um venv existente
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8001
```

- Após cada atualização do código, rode `alembic upgrade head` de novo.
- Porta 8001 é a esperada pelo frontend e pelo CORS (origens `:5173`).

## Frontend

```bash
cd frontend
npm install
npm run dev     # Vite em http://localhost:5173
npm run lint
npm test        # vitest run
npm run build
```

## Testes do backend

```bash
cd backend
pytest
```

Requer `DATABASE_URL_TESTE` no ambiente ou no `.env` e um Postgres acessível. Os testes criam/apagam tabelas — use só o banco `_test`.

## Docker (opcional)

```bash
cd backend
docker compose up --build   # Postgres no host :5433, API no host :8001
```

O container da API aplica `alembic upgrade head` ao iniciar e espera o Postgres ficar saudável. O banco do Compose usa o volume `backend_postgres_data`, separado do Postgres local. A API do Compose usa a porta 8001, então pare o uvicorn local antes.

## Integração contínua (GitHub Actions)

`.github/workflows/ci.yml` roda em todo push na `main` e em pull requests:

- **backend:** sobe um Postgres 18 temporário, aplica `alembic upgrade head` num banco vazio e roda `pytest` no banco `ecommerce_test`. Usa só valores de CI (nenhum segredo do repositório).
- **frontend:** `npm ci`, `npm run lint`, `npm test` e `npm run build` com Node 22.

O deploy continua automático no Render e na Vercel a cada push; o CI só valida.

## Deploy (Vercel + Render + Neon)

Arquivos: `render.yaml` (Blueprint do Render, raiz), `frontend/vercel.json` (rewrite da SPA para `index.html`), `frontend/.env.example`.

1. **Neon:** crie o projeto e copie a connection string (com `sslmode=require`).
2. **Render:** New > Blueprint apontando para o repositório. O serviço `ecommerce-api` usa `backend/Dockerfile` no plano free; preencha `DATABASE_URL` (Neon), `CLOUDINARY_*` e, depois do passo 3, `CORS_ORIGINS`. `SECRET_KEY` é gerada pelo Render. As migrações rodam a cada início do container; a porta vem de `PORT`.
3. **Vercel:** importe o repositório com Root Directory `frontend` (preset Vite) e defina `VITE_API_URL` com a URL do Render, sem barra no final. Como o Vite embute a variável no build, refaça o deploy depois de alterá-la.
4. Coloque a URL da Vercel em `CORS_ORIGINS` no Render (sem barra no final).

Limitações do plano grátis: a API dorme após ~15 min sem acesso (primeira requisição lenta) e o Neon suspende o banco ocioso (`pool_pre_ping` evita conexões mortas).
