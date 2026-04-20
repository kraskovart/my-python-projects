while True:
    num = input("Введи число (или 'exit' для выхода): ")

    if num.lower() == 'exit':
        print("До свидания")
        break

    try:
        num = int(num)
    except ValueError:
        print("Ошибка ввода!")
        continue

    for i in range (1, 11):
        print(f'{num} * {i} = {num * i}')
    print()