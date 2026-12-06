def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero")
    return a / b


def calculate_average(values):
    if not values:
        raise ValueError("Empty list")
    total = 0
    for value in values:
        total += value
    return total / len(values)


def power(base, exponent):
    return base ** exponent


def is_even(number):
    return number % 2 == 0
