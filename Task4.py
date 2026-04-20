tasks = []
print("Добро пожаловать в менеджер задач!")

while True:
    ask = input("Доступные команды: add, list, remove, exit: ".lower().strip())
    if ask == "add":
        problem = input("Напишите, какую задачу хотите добавить: ")
        tasks.append(problem)

    elif ask == "list":
        if not tasks:
            print("Список задач пуст!")
        else:
            for i, task in enumerate(tasks):
                print(f"{i + 1}. {task}".strip())

    elif ask == "remove":
        try:
            delete = int(input("Введите номер задачи для удаления: "))
            removed = tasks.pop(delete - 1)
            print(f"Задача '{removed}' удалена!")
        except ValueError:
            print("Ой, похоже вы ввели не числа, а неподходящий символ!")
        except IndexError:
            print("Ой, похоже вы ввели число большее, чем нужно!")


    elif ask == "exit":
        print("До свидания!".strip())
        break

    else:
        print("Неизвестная команда. Попробуй: add, list, remove, exit")