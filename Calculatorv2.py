OPERATIONS_HELP = "+, -, *, /, **, %"

def get_number(prompt):
    while True:
        try:
            return float(input(prompt).replace(",", "."))
        except ValueError:
            print("Введите число")

def divide(a, b):
    if b == 0:
        raise ValueError("на ноль делить нельзя")
    return a / b

def modulo(a, b):
    if b == 0:
        raise ValueError("на ноль делить нельзя")
    return a % b

def power(a, b):
    try:
        result = a ** b
    except ZeroDivisionError:
        raise ValueError("ноль нельзя возводить в отрицательную степень")
    except OverflowError:
        raise ValueError("слишком большое число")
    if isinstance(result, complex):
        raise ValueError("результат комплексный, не поддерживается")
    return result

OPERATIONS = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "*": lambda a, b: a * b,
    "/": divide,
    "**": power,
    "%": modulo,
}

def calculate(a, op, b):
    if op not in OPERATIONS:
        raise ValueError("неизвестная операция")
    return OPERATIONS[op](a, b)

def format_number(x):
    if x.is_integer():
        return str(int(x))
    return str(x)

def main():
    history = []
    print(f"Калькулятор. Операции: {OPERATIONS_HELP}. h - история, q - выход")

    while True:
        op = input("Операция (или q для выхода): ").strip().lower()

        if op == "q":
            print("Пока!")
            break

        if op == "h":
            if history:
                for line in history:
                    print(line)
            else:
                print("История пуста")
            continue

        if op not in OPERATIONS:
            print("Ошибка: неизвестная операция")
            continue

        a = get_number("Первое число: ")
        b = get_number("Второе число: ")

        try:
            result = calculate(a, op, b)
        except ValueError as e:
            print("Ошибка:", e)
            continue

        print("Результат:", format_number(result))
        history.append(f"{format_number(a)} {op} {format_number(b)} = {format_number(result)}")

if __name__ == '__main__':
    main()