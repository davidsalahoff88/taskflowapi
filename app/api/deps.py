from typing import Annotated, TypeVar

from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.base import Base
from app.db.session import get_session

SessionDep = Annotated[Session, Depends(get_session)]

M = TypeVar("M", bound=Base)


def fetch_or_404(session: Session, model: type[M], obj_id: int) -> M:
    obj = session.get(model, obj_id)
    if obj is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, f"{model.__name__} with id={obj_id} not found")
    return obj


def apply_patch(obj: Base, changes: dict) -> None:
    for field, value in changes.items():
        setattr(obj, field, value)
