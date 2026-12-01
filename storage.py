import json
from task import Task
from dataclasses import asdict


def save_list(mytasks: dict[str, Task]) -> None:
    my_dict = {}
    for key, value in mytasks.items():
        my_dict[key] = asdict(value)

    with open("dolist.json", "w", encoding="utf-8") as f:
        json.dump(my_dict, f, ensure_ascii=False, indent=2)


def load_list() -> dict[str, Task]:
    task_dict = {}
    try:
        with open("dolist.json", "r", encoding="utf-8") as f:
            tasks = json.load(f)
        for key, value in tasks.items():
            task_dict[key] = Task(value["title"], value["done"])
        return task_dict

    except FileNotFoundError:
        return task_dict
