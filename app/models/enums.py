from enum import StrEnum


class UserRole(StrEnum):
    OPERATOR = "operator"
    ADMIN = "admin"


class TaskStatus(StrEnum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    DONE = "done"


class TaskPriority(StrEnum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


def sql_in(column: str, enum: type[StrEnum]) -> str:
    values = ", ".join(f"'{item.value}'" for item in enum)
    return f"{column} IN ({values})"
