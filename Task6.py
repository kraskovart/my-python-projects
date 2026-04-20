import json

tasks = []

def open_task ():
    global tasks
    try:
        with open("tasks.json") as file:
            tasks = json.load(file)
            print(f"Загружены задачи: '{(tasks)}'")
    except FileNotFoundError:
        print("Файл не найден, начинаем с пустого списка")

def add_tasks():
    problem = input("Напишите, какую задачу хотите добавить: ")
    tasks.append(problem)
    print("Задача добавлена!")
    with open("tasks.json", "w") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=2)
        print("Данные записаны!")

def list_task ():
    if not tasks:
        print("Список задач пуст!")
    else:
        for i, task in enumerate(tasks):
            print(f"{i + 1}. {task}".strip())

def remove_task ():
    global tasks
    try:
        delete = int(input("Введите номер задачи для удаления: "))
        removed = tasks.pop(delete - 1)
        with open("tasks.json", "w") as file:
            json.dump(tasks, file, ensure_ascii=False, indent=2)
        print(f"Задача '{removed}' удалена!")
    except ValueError:
        print("Ой, похоже вы ввели не числа, а неподходящий символ!")
    except IndexError:
        print("Ой, похоже вы ввели число большее, чем нужно!")

def main():
    print("Добро пожаловать в менеджер задач!")
    open_task()
    while True:
        ask = input("Доступные команды: add, list, remove, exit: ").lower().strip()
        if ask == "add":
            add_tasks()
        elif ask == "list":
            list_task()
        elif ask == "remove":
            remove_task()
        elif ask == "exit":
            print("До свидания!")
            break
        else:
            print("Неизвестная команда. Попробуй: add, list, remove, exit")

if __name__ == "__main__":
    main()