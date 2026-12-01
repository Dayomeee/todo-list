import json
from task import Task
from dataclasses import asdict


def save_list(mytasks):
    my_dict = {}
    for key, value in mytasks.items():
        my_dict[key] = asdict(value)

    with open("dolist.json", "w", encoding="utf-8") as f:
        json.dump(my_dict, f, ensure_ascii=False, indent=2)


def load_list():
    try:
        with open("dolist.json", "r", encoding="utf-8") as f:
            tasks = json.load(f)
            task_dict = {}
        for key, value in tasks.items():
            task_dict[key] = Task(value["tittle"], value["done"])
        return task_dict

    except FileNotFoundError:
        return {}
