contacts = {}
print("Добро пожаловать в книгу контактов!")

while True:
    ask = input("Доступные команды: add, all, find, remove, exit: ").lower().strip()
    if ask == "add":
        UserName = input("Введите имя: ").strip()
        UserPhone = input("Введите номер телефона: ").strip()
        contacts[UserName] = UserPhone
        print("Контакт добавлен!")

    elif ask == "all":
        for name, phone in contacts.items():
            print(f"{name}: {phone}")

    elif ask == "find":
        UserName = input("Введите имя: ")
        if UserName in contacts:
            print(contacts.get(UserName))

    elif ask == "remove":
        UserName = input("Введите имя, которое хотите удалить: ")
        if UserName in contacts:
            del contacts[UserName]
            print("Контакт удален!")

    elif ask == "exit":
        print("Всего доброго!")
        break