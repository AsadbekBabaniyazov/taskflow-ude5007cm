from src.repository import TaskRepository


def test_add_list_and_complete_task(tmp_path):
    db_file = tmp_path / "test.db"
    repo = TaskRepository(db_path=db_file)

    created = repo.add_task("Настроить Codespace")
    assert created["id"] == 1
    assert created["done"] == 0

    tasks = repo.list_tasks()
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Настроить Codespace"

    assert repo.mark_done(created["id"]) is True
    updated_tasks = repo.list_tasks()
    assert updated_tasks[0]["done"] == 1