from dataclasses import dataclass

@dataclass
class Task:
    tittle: str
    done: bool = False

    def __str__(self):
        return f"Здача: {self.tittle} | {self.done}"
