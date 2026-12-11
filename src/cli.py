import argparse
from src.repository import TaskRepository


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Менеджер задач с проверкой требований")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Добавить задачу")
    add_parser.add_argument("title", help="Название задачи (3-120 символов)")
    add_parser.add_argument(
        "--priority",
        default="medium",
        help="Приоритет: low, medium, high (по умолчанию medium)",
    )
    add_parser.add_argument(
        "--due",
        default=None,
        dest="due_date",
        help="Срок в формате ГГГГ-ММ-ДД",
    )

    subparsers.add_parser("list", help="Показать задачи")

    done_parser = subparsers.add_parser("done", help="Закрыть задачу")
    done_parser.add_argument("task_id", type=int, help="ID задачи")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    repo = TaskRepository()

    try:
        if args.command == "add":
            task = repo.add_task(
                title=args.title,
                priority=args.priority,
                due_date=args.due_date,
            )
            due_part = f" [до {task['due_date']}]" if task["due_date"] else ""
            print(
                f"Добавлена #{task['id']} ({task['priority']}){due_part}: {task['title']}"
            )
        elif args.command == "list":
            tasks = repo.list_tasks()
            if not tasks:
                print("Задач пока нет.")
                return
            for t in tasks:
                status = "[x]" if t["done"] else "[ ]"
                due_part = f" (до {t['due_date']})" if t["due_date"] else ""
                print(f"{status} #{t['id']} [{t['priority']}]{due_part} — {t['title']}")
        elif args.command == "done":
            if repo.mark_done(args.task_id):
                print(f"Задача #{args.task_id} выполнена.")
            else:
                print(f"Задача #{args.task_id} не найдена.")
    except ValueError as err:
        print(f"Ошибка требования: {err}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()