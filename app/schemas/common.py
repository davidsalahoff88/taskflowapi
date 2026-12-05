from typing import Annotated, Any, ClassVar

from pydantic import BaseModel, ConfigDict, StringConstraints, model_validator

NonEmpty = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
HexColor = Annotated[str, StringConstraints(pattern=r"^#[0-9a-fA-F]{6}$")]


def bounded(max_length: int):
    return Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=max_length)]


class StrictIn(BaseModel):
    """Тело запроса: неизвестные и служебные поля (id, created_at...) -> 422."""

    model_config = ConfigDict(extra="forbid")


class PatchIn(StrictIn):
    """Тело PATCH. Обязательные в БД поля нельзя передать как null."""

    required_in_db: ClassVar[tuple[str, ...]] = ()

    @model_validator(mode="before")
    @classmethod
    def no_null_for_required(cls, data: Any) -> Any:
        if isinstance(data, dict):
            bad = [key for key in cls.required_in_db if key in data and data[key] is None]
            if bad:
                raise ValueError(f"null недопустим для полей: {', '.join(bad)}")
        return data


class Out(BaseModel):
    model_config = ConfigDict(from_attributes=True)
