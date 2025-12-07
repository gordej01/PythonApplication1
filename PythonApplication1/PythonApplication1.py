# Завдання 1. Арифметичні операції

a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))

print("Сума:", a + b)
print("Різниця:", a - b)
print("Добуток:", a * b)
print("Частка:", a / b)
print("Остача:", a % b)

# Завдання 2. Перевірка парності числа

num = int(input("Введіть число: "))

if num % 2 == 0:
    print("Число є парним.")
else:
    print("Число є непарним.")

# Завдання 3. Площа прямокутника

a = float(input("Введіть довжину прямокутника: "))
b = float(input("Введіть ширину прямокутника: "))

S = a * b
print("Площа прямокутника:", S)

# Додаткове завдання
# Гра "Вгадай число"

import random

secret = random.randint(1, 100)
guess = 0

while guess != secret:
    guess = int(input("Введіть число від 1 до 100: "))
    
    if guess < secret:
        print("Загадане число більше.")
    elif guess > secret:
        print("Загадане число менше.")
    else:
        print("Вітаю! Ви вгадали число!")
