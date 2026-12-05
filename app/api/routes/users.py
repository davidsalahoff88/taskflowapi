from fastapi import APIRouter, Query, Response, status
from sqlalchemy import select

from app.api.deps import SessionDep, apply_patch, fetch_or_404
from app.models import User
from app.schemas.user import UserIn, UserOut, UserPatch

router = APIRouter(prefix="/v1/users", tags=["users"])


@router.get("", response_model=list[UserOut])
def list_users(
    session: SessionDep,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    query = select(User)
    return session.scalars(query.order_by(User.id).offset(offset).limit(limit)).all()


@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int, session: SessionDep):
    return fetch_or_404(session, User, user_id)


@router.post("", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(data: UserIn, session: SessionDep):
    user = User(**data.model_dump(mode="json"))
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


@router.patch("/{user_id}", response_model=UserOut)
def update_user(user_id: int, data: UserPatch, session: SessionDep):
    user = fetch_or_404(session, User, user_id)
    apply_patch(user, data.model_dump(exclude_unset=True, mode="json"))
    session.commit()
    session.refresh(user)
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, session: SessionDep) -> Response:
    session.delete(fetch_or_404(session, User, user_id))
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
