from fastapi import APIRouter, Query, Response, status
from sqlalchemy import select

from app.api.deps import SessionDep, apply_patch, fetch_or_404
from app.models import Project
from app.schemas.project import ProjectIn, ProjectOut, ProjectPatch

router = APIRouter(prefix="/v1/projects", tags=["projects"])


@router.get("", response_model=list[ProjectOut])
def list_projects(
    session: SessionDep,
    limit: int = Query(50, ge=1, le=200),
    offset: int = Query(0, ge=0),
):
    query = select(Project)
    return session.scalars(query.order_by(Project.id).offset(offset).limit(limit)).all()


@router.get("/{project_id}", response_model=ProjectOut)
def get_project(project_id: int, session: SessionDep):
    return fetch_or_404(session, Project, project_id)


@router.post("", response_model=ProjectOut, status_code=status.HTTP_201_CREATED)
def create_project(data: ProjectIn, session: SessionDep):
    project = Project(**data.model_dump(mode="json"))
    session.add(project)
    session.commit()
    session.refresh(project)
    return project


@router.patch("/{project_id}", response_model=ProjectOut)
def update_project(project_id: int, data: ProjectPatch, session: SessionDep):
    project = fetch_or_404(session, Project, project_id)
    apply_patch(project, data.model_dump(exclude_unset=True, mode="json"))
    session.commit()
    session.refresh(project)
    return project


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_project(project_id: int, session: SessionDep) -> Response:
    session.delete(fetch_or_404(session, Project, project_id))
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
