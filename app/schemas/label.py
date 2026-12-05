from app.models.label import DEFAULT_COLOR
from app.schemas.common import HexColor, Out, PatchIn, StrictIn, bounded


class LabelIn(StrictIn):
    name: bounded(64)
    color: HexColor = DEFAULT_COLOR


class LabelPatch(PatchIn):
    required_in_db = ("name", "color")

    name: bounded(64) | None = None
    color: HexColor | None = None


class LabelOut(Out):
    id: int
    name: str
    color: str
