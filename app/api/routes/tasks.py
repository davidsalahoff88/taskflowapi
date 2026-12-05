from fastapi import APIRouter, Query, Response, status
from sqlalchemy import select

from app.api.deps import SessionDep, apply_patch, fetch_or_404
from app.models import Task
from app.models.enums import TaskStatus
from app.schemas.task import TaskIn, TaskOut, TaskPatch

router = APIRouter(prefix="/v1/tasks", tags=["tasks"])


@router.get("", response_model=list[TaskOut])
def list_tasks(
    session: SessionDep,
    project_id: int | None = Query(None, description="Фильтр по проекту"),
    status_: TaskStatus | None = Query(None, alias="status", description="Фильтр по статусу"),
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    query = select(Task)
    if project_id is not None:
        query = query.where(Task.project_id == project_id)
    if status_ is not None:
        query = query.where(Task.status == status_.value)
    return session.scalars(query.order_by(Task.id).offset(offset).limit(limit)).all()


@router.get("/{task_id}", response_model=TaskOut)
def get_task(task_id: int, session: SessionDep):
    return fetch_or_404(session, Task, task_id)


@router.post("", response_model=TaskOut, status_code=status.HTTP_201_CREATED)
def create_task(data: TaskIn, session: SessionDep):
    task = Task(**data.model_dump(mode="json"))
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


@router.patch("/{task_id}", response_model=TaskOut)
def update_task(task_id: int, data: TaskPatch, session: SessionDep):
    task = fetch_or_404(session, Task, task_id)
    apply_patch(task, data.model_dump(exclude_unset=True, mode="json"))
    session.commit()
    session.refresh(task)
    return task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int, session: SessionDep) -> Response:
    session.delete(fetch_or_404(session, Task, task_id))
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
