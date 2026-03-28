"""Task logic for the example app."""


DEFAULT_TASKS = [
    {"title": "Write docs", "priority": 2, "done": False},
    {"title": "Fix login bug", "priority": 3, "done": True},
    {"title": "Review PR", "priority": 1, "done": False},
]


def list_tasks(tasks: list[dict]) -> list[dict]:
    """Return tasks sorted by priority."""
    return sorted(tasks, key=lambda task: task["priority"])


def search_tasks(tasks: list[dict], query: str) -> list[dict]:
    """Return tasks that match the search query."""
    return [task for task in tasks if query in task["title"]]


def add_task(tasks: list[dict], title: str, priority: int = 1) -> list[dict]:
    """Create a new task and return the updated list."""
    updated = list(tasks)
    updated.append({"title": title, "priority": priority, "done": False})
    return updated
