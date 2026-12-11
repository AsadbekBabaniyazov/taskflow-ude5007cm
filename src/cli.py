import argparse
from src.repository import TaskRepository


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Менеджер задач на SQLite")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Добавить задачу")
    add_parser.add_argument("title", help="Текст задачи")

    subparsers.add_parser("list", help="Показать все задачи")

    done_parser = subparsers.add_parser("done", help="Отметить задачу выполненной")
    done_parser.add_argument("task_id", type=int, help="ID задачи")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    repo = TaskRepository()

    if args.command == "add":
        task = repo.add_task(args.title)
        print(f"Добавлена задача #{task['id']}: {task['title']}")
    elif args.command == "list":
        tasks = repo.list_tasks()
        if not tasks:
            print("Задач пока нет.")
            return
        for t in tasks:
            status = "[x]" if t["done"] else "[ ]"
            print(f"{status} #{t['id']} — {t['title']}")
    elif args.command == "done":
        updated = repo.mark_done(args.task_id)
        if updated:
            print(f"Задача #{args.task_id} отмечена как выполненная.")
        else:
            print(f"Задача #{args.task_id} не найдена.")


if __name__ == "__main__":
    main()