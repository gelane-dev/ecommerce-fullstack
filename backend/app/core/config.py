import os

from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")

# sem chave própria qualquer um poderia assinar tokens com o valor padrão público
if not SECRET_KEY:
    raise RuntimeError("Defina SECRET_KEY no ambiente ou no backend/.env")


def _montar_database_url() -> str:
    # em produção (Render + Neon) a conexão vem pronta em DATABASE_URL;
    # localmente ela é montada a partir das variáveis DB_*
    url = os.getenv("DATABASE_URL")
    if not url:
        return (
            f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
            f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
        )

    # o Neon entrega postgres:// ou postgresql://; o SQLAlchemy precisa do driver
    for prefixo in ("postgres://", "postgresql://"):
        if url.startswith(prefixo):
            return "postgresql+psycopg2://" + url[len(prefixo):]
    return url


DATABASE_URL = _montar_database_url()

# origens liberadas no CORS, separadas por vírgula (ex.: a URL da Vercel)
CORS_ORIGINS = [
    origem.strip().rstrip("/")
    for origem in os.getenv(
        "CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173"
    ).split(",")
    if origem.strip()
]