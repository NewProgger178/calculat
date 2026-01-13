def add(a, b):
    """Сложение двух чисел"""
    return a + b

def subtract(a, b):
    """Вычитание двух чисел"""
    return a - b

def multiply(a, b):
    """Умножение двух чисел"""
    return a * b

def divide(a, b: object):
    """Деление двух чисел"""
    if b == 0:
        return "Ошибка: деление на ноль"
    return a / b