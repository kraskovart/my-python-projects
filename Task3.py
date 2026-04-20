import random

is_target = False
print("Добро пожаловать в игру 'Угадай число'")
target = random.randint(1, 100)
count = 0


while is_target == False:
    guess = int(input("Введи число от 1 до 100: ".strip()))
    count += 1
    if guess > target:
        print("Не верно! Нужно меньшее число")

    elif guess < target:
        print("Не верно! Нужно большее число")

    if guess == target:
        is_target = True
        print("Ты угадал!")
        print(count)

