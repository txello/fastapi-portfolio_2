from importlib import import_module
from fastapi import FastAPI
import uvicorn

from config import env_project, api_version


app = FastAPI(
    debug=env_project.FASTAPI_DEBUG,
    docs_url=env_project.FASTAPI_DOCS_URL if env_project.FASTAPI_DOCS else None
)

router = import_module(f"api.{api_version}").router
app.include_router(router)

uvicorn.run(app,
    host=env_project.FASTAPI_HOST,
    port=env_project.FASTAPI_PORT
)
