from datetime import datetime

from pydantic import PositiveInt

from app.models.enums import TaskPriority, TaskStatus
from app.schemas.common import Out, PatchIn, StrictIn, bounded


class TaskIn(StrictIn):
    project_id: PositiveInt
    assignee_id: PositiveInt | None = None
    label_id: PositiveInt | None = None
    title: bounded(200)
    description: str | None = None
    status: TaskStatus = TaskStatus.OPEN
    priority: TaskPriority = TaskPriority.MEDIUM


class TaskPatch(PatchIn):
    required_in_db = ("project_id", "title", "status", "priority")

    project_id: PositiveInt | None = None
    assignee_id: PositiveInt | None = None
    label_id: PositiveInt | None = None
    title: bounded(200) | None = None
    description: str | None = None
    status: TaskStatus | None = None
    priority: TaskPriority | None = None


class TaskOut(Out):
    id: int
    project_id: int
    assignee_id: int | None
    label_id: int | None
    title: str
    description: str | None
    status: TaskStatus
    priority: TaskPriority
    created_at: datetime
    updated_at: datetime
