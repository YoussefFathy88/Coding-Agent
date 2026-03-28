"""Simple tests for the example app."""

from task_service import DEFAULT_TASKS, add_task, list_tasks, search_tasks


def test_add_task() -> None:
    tasks = add_task(DEFAULT_TASKS, "Ship release", 3)
    assert len(tasks) == len(DEFAULT_TASKS) + 1
    assert tasks[-1]["title"] == "Ship release"


def test_search_is_case_insensitive() -> None:
    results = search_tasks(DEFAULT_TASKS, "fix")
    assert len(results) == 1
    assert results[0]["title"] == "Fix login bug"


def test_tasks_sorted_high_to_low_priority() -> None:
    tasks = list_tasks(DEFAULT_TASKS)
    priorities = [task["priority"] for task in tasks]
    assert priorities == [3, 2, 1]


def run_tests() -> None:
    test_add_task()
    test_search_is_case_insensitive()
    test_tasks_sorted_high_to_low_priority()
    print("All tests passed.")


if __name__ == "__main__":
    run_tests()
