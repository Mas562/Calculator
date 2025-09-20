def calculator():
    print("Добро пожаловать в калькулятор!")
    print("Доступные операции: +, -, *, /, ** (возведение в степень), % (остаток)")
    print("Введите 'exit' для выхода.\n")

    while True:
        try:
            # Получаем выражение от пользователя
            user_input = input("Введите выражение (например, 5 + 3): ").strip()

            if user_input.lower() == 'exit':
                print("Спасибо за использование калькулятора! До свидания!")
                break

            # Разделяем ввод на части (число, оператор, число)
            parts = user_input.split()
            if len(parts) != 3:
                print("Ошибка: введите выражение в формате 'число оператор число'.")
                continue

            num1, operator, num2 = parts
            num1 = float(num1)
            num2 = float(num2)

            # Выполняем операцию
            if operator == '+':
                result = num1 + num2
            elif operator == '-':
                result = num1 - num2
            elif operator == '*':
                result = num1 * num2
            elif operator == '/':
                if num2 == 0:
                    print("Ошибка: деление на ноль!")
                    continue
                result = num1 / num2
            elif operator == '**':
                result = num1 ** num2
            elif operator == '%':
                if num2 == 0:
                    print("Ошибка: деление на ноль!")
                    continue
                result = num1 % num2
            else:
                print(f"Ошибка: неизвестный оператор '{operator}'.")
                continue

            # Выводим результат
            print(f"Результат: {num1} {operator} {num2} = {result}\n")

        except ValueError:
            print("Ошибка: введите корректные числа.")
        except Exception as e:
            print(f"Произошла ошибка: {e}")


# Запуск калькулятора
if __name__ == "__main__":
    calculator()