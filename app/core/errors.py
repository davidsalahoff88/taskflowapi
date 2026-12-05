"""Глобальная обработка ошибок БД: нарушения ограничений -> 409, а не 500."""

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

PG_MESSAGES = {
    "23505": "Value must be unique",
    "23503": "Foreign key constraint failed",
    "23502": "Required value is missing",
    "23514": "Check constraint failed",
}


async def integrity_error_handler(request: Request, exc: IntegrityError) -> JSONResponse:
    orig = exc.orig
    code = getattr(orig, "pgcode", None) or getattr(orig, "sqlstate", None)
    diag = getattr(orig, "diag", None)
    return JSONResponse(
        status_code=status.HTTP_409_CONFLICT,
        content={
            "error": "conflict",
            "message": PG_MESSAGES.get(code, "Database constraint violated"),
            "constraint": getattr(diag, "constraint_name", None),
            "detail": getattr(diag, "message_detail", None),
        },
    )


def register_error_handlers(app: FastAPI) -> None:
    app.add_exception_handler(IntegrityError, integrity_error_handler)
