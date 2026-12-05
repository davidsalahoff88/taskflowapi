from datetime import datetime

from app.schemas.common import Out, PatchIn, StrictIn, bounded


class ProjectIn(StrictIn):
    name: bounded(200)
    description: str | None = None


class ProjectPatch(PatchIn):
    required_in_db = ("name",)

    name: bounded(200) | None = None
    description: str | None = None


class ProjectOut(Out):
    id: int
    name: str
    description: str | None
    created_at: datetime
