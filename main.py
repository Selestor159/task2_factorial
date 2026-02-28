import math

try:
    number = int(input("Введите число: "))

    if number < 0:
        print("Ошибка: число должно быть положительным!")
    else:
        result = math.factorial(number)
        print(f"{number}! = {result}")

except ValueError:
    print("Ошибка: введите целое число!")