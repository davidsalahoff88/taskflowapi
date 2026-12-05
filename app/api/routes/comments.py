from fastapi import APIRouter, Query, Response, status
from sqlalchemy import select

from app.api.deps import SessionDep, apply_patch, fetch_or_404
from app.models import Comment
from app.schemas.comment import CommentIn, CommentOut, CommentPatch

router = APIRouter(prefix="/v1/comments", tags=["comments"])


@router.get("", response_model=list[CommentOut])
def list_comments(
    session: SessionDep,
    task_id: int | None = Query(None, description="Фильтр по задаче"),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    query = select(Comment)
    if task_id is not None:
        query = query.where(Comment.task_id == task_id)
    return session.scalars(query.order_by(Comment.id).offset(offset).limit(limit)).all()


@router.get("/{comment_id}", response_model=CommentOut)
def get_comment(comment_id: int, session: SessionDep):
    return fetch_or_404(session, Comment, comment_id)


@router.post("", response_model=CommentOut, status_code=status.HTTP_201_CREATED)
def create_comment(data: CommentIn, session: SessionDep):
    comment = Comment(**data.model_dump(mode="json"))
    session.add(comment)
    session.commit()
    session.refresh(comment)
    return comment


@router.patch("/{comment_id}", response_model=CommentOut)
def update_comment(comment_id: int, data: CommentPatch, session: SessionDep):
    comment = fetch_or_404(session, Comment, comment_id)
    apply_patch(comment, data.model_dump(exclude_unset=True, mode="json"))
    session.commit()
    session.refresh(comment)
    return comment


@router.delete("/{comment_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_comment(comment_id: int, session: SessionDep) -> Response:
    session.delete(fetch_or_404(session, Comment, comment_id))
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
