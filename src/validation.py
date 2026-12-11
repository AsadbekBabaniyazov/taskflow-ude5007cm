from datetime import datetime
from typing import Optional

ALLOWED_PRIORITIES = ("low", "medium", "high")
MIN_TITLE_LEN = 3
MAX_TITLE_LEN = 120


def validate_title(title: str) -> str:
    cleaned = title.strip()
    if len(cleaned) < MIN_TITLE_LEN:
        raise ValueError(
            f"Название задачи должно содержать минимум {MIN_TITLE_LEN} символа."
        )
    if len(cleaned) > MAX_TITLE_LEN:
        raise ValueError(
            f"Название задачи не должно превышать {MAX_TITLE_LEN} символов."
        )
    return cleaned


def validate_priority(priority: str) -> str:
    normalized = priority.strip().lower()
    if normalized not in ALLOWED_PRIORITIES:
        raise ValueError(
            f"Недопустимый приоритет '{priority}'. Допустимые значения: {', '.join(ALLOWED_PRIORITIES)}."
        )
    return normalized


def validate_due_date(due_date: Optional[str]) -> Optional[str]:
    if due_date is None:
        return None
    cleaned = due_date.strip()
    try:
        datetime.strptime(cleaned, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError(
            f"Некорректная дата '{due_date}'. Используйте формат ГГГГ-ММ-ДД (например, 2026-12-20)."
        ) from exc
    return cleaned