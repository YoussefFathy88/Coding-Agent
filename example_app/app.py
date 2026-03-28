"""CLI entry point for the example app."""

from formatters import render_task_list
from task_service import DEFAULT_TASKS, add_task, list_tasks, search_tasks


def main() -> None:
    tasks = list(DEFAULT_TASKS)

    print("Example Task App")
    print("1. List tasks")
    print("2. Search tasks")
    print("3. Add task")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        print(render_task_list(list_tasks(tasks)))
        return

    if choice == "2":
        query = input("Search: ").strip()
        print(render_task_list(search_tasks(tasks, query)))
        return

    if choice == "3":
        title = input("Task title: ").strip()
        priority = int(input("Priority (1-3): ").strip())
        tasks = add_task(tasks, title, priority)
        print(render_task_list(list_tasks(tasks)))
        return

    print("Unknown option.")


if __name__ == "__main__":
    main()
