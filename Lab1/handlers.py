from math import factorial


def calculate_linear_result(b, c):
    y = ((b * c ** 0.5) / 2 ** b) - ((c * b ** 0.5) / 2 ** c)
    return f"Результат: {y:.2f}"


def read_data_from_file_linear():
    try:
        with open("linear.txt", "r") as file:
            lines = file.readlines()
            b = float(lines[0].strip().split(":")[1])
            c = float(lines[1].strip().split(":")[1])
            return b, c
    except Exception as e:
        print(f"Помилка при зчитуванні даних з файлу: {e}")
        return None, None


def calculate_branching_result(x, a, b):
    if x > 0:
        y = a * x ** 3 - b * x ** 2
        return f"Результат: {y:.2f}"
    else:
        y = b * x ** 3 + a * x ** 2
        return f"Результат: {y:.2f}"


def read_data_from_file_branching():
    try:
        with open("branching.txt", "r") as file:
            lines = file.readlines()
            x = float(lines[0].strip().split(":")[1])
            a = float(lines[1].strip().split(":")[1])
            b = float(lines[2].strip().split(":")[1])
            return x, a, b
    except Exception as e:
        print(f"Помилка при зчитуванні даних з файлу: {e}")
        return None, None


def calculate_cyclic_result(j, i, n):
    product, suma = 1, 0

    for j1 in range(j, n + 1):
        product *= factorial(j1)

    for i1 in range(i, n + 1):
        suma += factorial(i1)

    f = product - suma
    return f"Результат: {f}"


def read_data_from_file_cyclic():
    try:
        with open("cyclic.txt", "r") as file:
            lines = file.readlines()
            j = int(lines[0].strip().split(":")[1])
            i = int(lines[1].strip().split(":")[1])
            n = int(lines[2].strip().split(":")[1])
            return j, i, n
    except Exception as e:
        print(f"Помилка при зчитуванні даних з файлу: {e}")
        return None, None
