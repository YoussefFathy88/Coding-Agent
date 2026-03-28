"""Formatting helpers for the example app."""


def render_task(task: dict) -> str:
    done_marker = "x" if task["done"] else " "
    return f"[{done_marker}] {task['title']} (priority: {task['priority']})"


def render_task_list(tasks: list[dict]) -> str:
    if not tasks:
        return "No tasks found."
    return "\n".join(render_task(task) for task in tasks)
