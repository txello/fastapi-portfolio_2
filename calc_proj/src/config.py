from envserv import EnvBase

from utils.db import create_async_url


class ProjectEnv(EnvBase):
    # FastAPI настройки
    FASTAPI_HOST: str = "127.0.0.1"
    FASTAPI_PORT: int = 8000
    FASTAPI_DEBUG: bool = "True"
    FASTAPI_DOCS: bool = "True"
    FASTAPI_DOCS_URL: str = "/docs"

    # Настройки базы данных
    DB_ENGINE: str = "postgresql+asyncpg"
    DB_HOST: str = "127.0.0.1"
    DB_PORT: int = 5432
    DB_NAME: str = "calc_db"
    DB_USER: str = "user"
    DB_PASSWORD: str = "password"

###

env_project = ProjectEnv()

db_url = create_async_url(
    env_project.DB_ENGINE,
    env_project.DB_HOST,
    env_project.DB_PORT,
    env_project.DB_NAME,
    env_project.DB_USER,
    env_project.DB_PASSWORD,
)

api_version = "v1"
