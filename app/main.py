from fastapi import FastAPI

from app.api.routes import comments, health, labels, projects, tasks, users
from app.core.config import get_settings
from app.core.errors import register_error_handlers


def create_app() -> FastAPI:
    # Схема БД создаётся только миграциями Alembic, create_all() не вызывается.
    application = FastAPI(title=get_settings().app_name, version="1.0.0")
    register_error_handlers(application)
    application.include_router(health.router)
    for module in (users, projects, labels, tasks, comments):
        application.include_router(module.router)
    return application


app = create_app()
