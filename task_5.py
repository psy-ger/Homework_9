from typing import Callable


def apply_operation(x: int, operation: Callable[[int], int]) -> int:
    """
    Застосовує функцію operation до числа x.
    """
    return operation(x)


def square(n: int) -> int:
    return n * n


def double(n: int) -> int:
    return n * 2


# Приклади використання
print(apply_operation(5, square))  # 25
print(apply_operation(5, double))  # 10
