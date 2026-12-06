def add(a, b):`n    return a + b`n`n`ndef subtract(a, b):`n    return a - b`n`n`ndef multiply(a, b):`n    return a * b`n`n`ndef divide(a, b):`n    if b == 0:`n        raise ValueError("Division by zero")`n    return a / b`n`n`ndef calculate_average(values):`n    if not values:`n        raise ValueError("Empty list")`n    total = 0`n    for value in values:`n        total += value`n    return total / len(values)`n


def power(base, exponent):
    return base ** exponent

