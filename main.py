from basic_operations import *

def main():
    print("=== Умный калькулятор ===")
    print("1. Базовые операции (+, -, *, /)")
    print("2. Геометрические вычисления")
    print("3. Финансовые расчеты")
    print("4. Конвертер единиц")

    choice = input("Выберите категорию (1-4): ")

    if choice == "1":
        print("\n--- Базовые операции ---")
        num1 = float(input("Введите первое число: "))
        num2 = float(input("Введите второе число: "))
        op = input("Выберите операцию (+, -, *, /): ")

        if op == "+":
            result = add(num1, num2)
        elif op == "-":
            result = subtract(num1, num2)
        elif op == "*":
            result = multiply(num1, num2)
        elif op == "/":
            result = divide(num1, num2)
        else:
            result = "Неизвестная операция"

        print(f"Результат: {result}")

    elif choice == "2":
        print("Геометрические вычисления будут здесь...")
    elif choice == "3":
        print("Финансовые расчеты будут здесь...")
    elif choice == "4":
        print("Конвертер единиц будет здесь...")
    else:
        print("Неверный выбор!")


if __name__ == "__main__":
    main()
