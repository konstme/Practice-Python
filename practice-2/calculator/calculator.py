def add_numbers(a, b):
    """Возвращает сумму двух чисел."""
    return a + b


def divide(a, b):
    """Вернуть частное; при нулевом делителе вызвать ValueError."""
    if b == 0:
        raise ValueError('Делить на ноль нельзя.')
    return a / b
