from fastapi import APIRouter, Query, Response, status
from sqlalchemy import select

from app.api.deps import SessionDep, apply_patch, fetch_or_404
from app.models import Label
from app.schemas.label import LabelIn, LabelOut, LabelPatch

router = APIRouter(prefix="/v1/labels", tags=["labels"])


@router.get("", response_model=list[LabelOut])
def list_labels(
    session: SessionDep,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    query = select(Label)
    return session.scalars(query.order_by(Label.id).offset(offset).limit(limit)).all()


@router.get("/{label_id}", response_model=LabelOut)
def get_label(label_id: int, session: SessionDep):
    return fetch_or_404(session, Label, label_id)


@router.post("", response_model=LabelOut, status_code=status.HTTP_201_CREATED)
def create_label(data: LabelIn, session: SessionDep):
    label = Label(**data.model_dump(mode="json"))
    session.add(label)
    session.commit()
    session.refresh(label)
    return label


@router.patch("/{label_id}", response_model=LabelOut)
def update_label(label_id: int, data: LabelPatch, session: SessionDep):
    label = fetch_or_404(session, Label, label_id)
    apply_patch(label, data.model_dump(exclude_unset=True, mode="json"))
    session.commit()
    session.refresh(label)
    return label


@router.delete("/{label_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_label(label_id: int, session: SessionDep) -> Response:
    session.delete(fetch_or_404(session, Label, label_id))
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
