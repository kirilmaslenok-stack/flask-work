import math


def ask_int(text):
    while True:
        try:
            return int(input(text))
        except ValueError:
            print("Ошибка, введите целое число")


def ask_float(text):
    while True:
        try:
            return float(input(text))
        except ValueError:
            print("Ошибка, введите число")


def func(choice, x):
    if choice == 1:
        return x ** 2
    if choice == 2:
        return math.sin(x)
    if choice == 3:
        return math.exp(x)
    return 1 / x


print("=== Калькулятор интеграла ===")

while True:
    print("\n1. x^2")
    print("2. sin(x)")
    print("3. e^x")
    print("4. 1/x")
    choice = ask_int("Ваш выбор (1-4): ")
    if choice not in (1, 2, 3, 4):
        print("Нужна цифра от 1 до 4")
        continue

    a = ask_float("Нижний предел a: ")
    b = ask_float("Верхний предел b: ")
    if choice == 4 and min(a, b) <= 0 <= max(a, b):
        print("Ошибка: на отрезке не должно быть нуля")
        continue

    n = ask_int("Количество разбиений n: ")
    while n <= 0:
        print("n должно быть больше 0")
        n = ask_int("Количество разбиений n: ")

    method = ask_int("Метод (1 - прямоугольники, 2 - трапеции): ")
    while method not in (1, 2):
        print("Нужно 1 или 2")
        method = ask_int("Метод (1 - прямоугольники, 2 - трапеции): ")

    h = (b - a) / n
    total = 0

    if method == 1:
        for i in range(n):
            x = a + (i + 0.5) * h
            total += func(choice, x)
        result = total * h
    else:
        total = (func(choice, a) + func(choice, b)) / 2
        for i in range(1, n):
            total += func(choice, a + i * h)
        result = total * h

    print("Результат:", round(result, 8))

    again = input("\nПосчитать ещё раз? (да/нет): ")
    if again != "да":
        print("До свидания!")
        break