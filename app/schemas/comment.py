from datetime import datetime

from pydantic import PositiveInt

from app.schemas.common import NonEmpty, Out, PatchIn, StrictIn


class CommentIn(StrictIn):
    task_id: PositiveInt
    author_id: PositiveInt
    body: NonEmpty


class CommentPatch(PatchIn):
    required_in_db = ("body",)

    body: NonEmpty | None = None


class CommentOut(Out):
    id: int
    task_id: int
    author_id: int
    body: str
    created_at: datetime
