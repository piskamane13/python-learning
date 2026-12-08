import random

def guess_number():
print("Добро пожаловать в игру «Угадай число»!")
print("Я загадал число от 1 до 100.")

secret = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("Твой вариант: "))
        attempts += 1

        if guess < secret:
            print("Загаданное число больше")
        elif guess > secret:
            print("Загаданное число меньше")
        else:
            print(f"\nПоздравляю! Ты угадал число {secret} за {attempts} попыток.")
            break

    except ValueError:
        print("Ошибка: нужно ввести целое число!")
def main():
while True:
guess_number()

    again = input("\nХочешь сыграть ещё раз? (да/нет): ").strip().lower()
    if again not in ("да", "д", "yes", "y"):
        print("Спасибо за игру!")
        break
if name == "main":
main()