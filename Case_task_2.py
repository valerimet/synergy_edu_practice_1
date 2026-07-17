import random

def play_guess_the_number():
    secret_number = random.randint(1, 100)
    max_attempts = 7
    attempts_left = max_attempts

    print("Добро пожаловать в игру «Угадай число»!")
    print(f"Я загадал число от 1 до 100. У вас есть {max_attempts} попыток.")

    while attempts_left > 0:
        try:
            guess = int(input("Введите ваше предположение: "))
            if guess < 1 or guess > 100:
                print("Пожалуйста, введите число в диапазоне от 1 до 100.")
                continue
        except ValueError:
            print("Некорректный ввод. Пожалуйста, введите целое число.")
            continue

        if guess == secret_number:
            print(f"Поздравляю! Вы угадали число {secret_number}!")
            return
        elif guess < secret_number:
            print("Слишком маленькое число.")
        else:
            print("Слишком большое число.")

        attempts_left -= 1
        if attempts_left > 0:
            print(f"Осталось попыток: {attempts_left}")
        else:
            print(f"Попытки закончились. Загаданное число было: {secret_number}")

if __name__ == "__main__":
    play_guess_the_number()
