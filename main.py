from task import Task
from storage import save_list, load_list


class TaskList:
    def __init__(self) -> None:
        self.todo_list = load_list()

    def add(self, title: str) -> None:
        self.todo_list[title] = Task(title)
        save_list(self.todo_list)

    def complete(self, title: str) -> bool:
        if title in self.todo_list:
            self.todo_list[title].done = True
            save_list(self.todo_list)
            return True
        return False

    def delete(self, title: str) -> bool:
        try:
            del self.todo_list[title]
            save_list(self.todo_list)
            return True
        except KeyError:
            return False

    def list_all(self) -> None:
        for line in self.todo_list.values():
            print(line)


def main():
    tasklist = TaskList()

    while True:
        print("Список дел")
        print(
            "1. Добавить задачу",
            "2. Отметить как выполненную",
            "3. Удалить задачу",
            "4. Показать весь список дел",
            "5. Выйти из программы",
            sep="\n",
        )
        print("Ваш выбор: ", end="")
        operation = input()
        if operation == "1":
            print("Введите задачу: ", end="")
            title = input()
            tasklist.add(title)
            print("Задача добавлена в список дел!")
        elif operation == "2":
            print("Введите задачу которую хотите отметить выполненой: ", end="")
            title = input()
            if tasklist.complete(title):
                print("Задача отмечена как выполненная")
            else:
                print("Такой задачи не существует")
        elif operation == "3":
            print("Введите задачу которую вы хотели бы удалить: ", end="")
            title = input()
            if tasklist.delete(title):
                print("Задача успешно удалена")
            else:
                print("Такой задачи не существует")
        elif operation == "4":
            tasklist.list_all()
        elif operation == "5":
            break
        else:
            print("Такой операции не существует, введите число от 1 до 5")


if __name__ == "__main__":
    main()
