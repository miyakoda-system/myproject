def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def modulo(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a % b


def power(base, exponent):
    if base == 0 and exponent < 0:
        raise ValueError("Cannot raise 0 to a negative power")
    return base ** exponent


def sqrt(n):
    if n < 0:
        raise ValueError("Cannot take square root of a negative number")
    return n ** 0.5


def factorial(n):
    if isinstance(n, bool) or not isinstance(n, int) or n < 0:
        raise ValueError("Factorial is only defined for non-negative integers")
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
