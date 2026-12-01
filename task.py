from dataclasses import dataclass


@dataclass
class Task:
    title: str
    done: bool = False

    def __str__(self) -> str:
        return f"Здача: {self.title} | {self.done}"
