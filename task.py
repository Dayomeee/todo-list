from dataclasses import dataclass


@dataclass
class Task:
    title: str
    done: bool = False

    def __str__(self) -> str:
        return f"Задача: {self.title} | {self.done}"
