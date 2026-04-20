birth_age=int(input("enter your age: "))

age= 2026 - birth_age

if age < 0:
    print("Ого, ты из будущего в свои ", age, " лет")
elif age <= 18:
    print("Тебе всего ", age, ", ты еще очень молод!")
elif 18 < age <= 30:
    print("Самое время учиться, ведь тебе уже ", age)
elif 30 < age <= 60:
    print("Ты в самом расцвете сил в свои ", age, " лет")
else:
    print("Мудрость приходит с годами!")
