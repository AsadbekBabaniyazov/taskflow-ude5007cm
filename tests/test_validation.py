import pytest
from src.repository import TaskRepository


def test_requirements_happy_path(tmp_path):
    repo = TaskRepository(db_path=tmp_path / "req.db")
    task = repo.add_task(
        title="  Сдать отчёт по модулю  ",
        priority="HIGH",
        due_date="2026-12-20",
    )
    assert task["title"] == "Сдать отчёт по модулю"
    assert task["priority"] == "high"
    assert task["due_date"] == "2026-12-20"
    assert task["done"] == 0


@pytest.mark.parametrize(
    "title,priority,due_date",
    [
        ("ок", "medium", None),            # слишком короткое название
        ("x" * 121, "medium", None),       # слишком длинное название
        ("Норм задача", "urgent", None),   # неверный приоритет
        ("Норм задача", "low", "20-12-2026"),  # неверный формат даты
    ],
)
def test_requirements_reject_invalid_inputs(tmp_path, title, priority, due_date):
    repo = TaskRepository(db_path=tmp_path / "req_bad.db")
    with pytest.raises(ValueError):
        repo.add_task(title=title, priority=priority, due_date=due_date)