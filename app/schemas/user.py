from datetime import datetime

from pydantic import EmailStr, Field

from app.models.enums import UserRole
from app.schemas.common import Out, PatchIn, StrictIn, bounded


class UserIn(StrictIn):
    email: EmailStr = Field(max_length=255)
    display_name: bounded(255)
    role: UserRole = UserRole.OPERATOR


class UserPatch(PatchIn):
    required_in_db = ("email", "display_name", "role")

    email: EmailStr | None = Field(None, max_length=255)
    display_name: bounded(255) | None = None
    role: UserRole | None = None


class UserOut(Out):
    id: int
    email: str
    display_name: str
    role: UserRole
    created_at: datetime
