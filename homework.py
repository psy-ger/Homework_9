from typing import List, Tuple, Union, Optional, TypeVar, Callable

# Завдання 1


def calculate_discount(price: float, discount: float) -> float:
    if discount > 100:
        return 0.0
    return price * (1 - discount / 100)

# Завдання 2


def filter_adults(people: List[Tuple[str, int]]) -> List[Tuple[str, int]]:
    return [person for person in people if person[1] >= 18]

# Завдання 3


def parse_input(value: Union[int, str]) -> Optional[int]:
    if isinstance(value, int):
        return value
    try:
        return int(value)
    except (ValueError, TypeError):
        return None

# Завдання 4


T = TypeVar('T')


def get_first(items: List[T]) -> Optional[T]:
    if items:
        return items[0]
    return None

# Завдання 5


def apply_operation(x: int, operation: Callable[[int], int]) -> int:
    return operation(x)


def square(n: int) -> int:
    return n * n


def double(n: int) -> int:
    return n * 2


if __name__ == "__main__":
    print(calculate_discount(100, 20))   # 80.0
    print(calculate_discount(50, 110))   # 0.0

    people = [("Андрій", 25), ("Олег", 16), ("Марія", 19), ("Ірина", 15)]
    print(filter_adults(people))  # [("Андрій", 25), ("Марія", 19)]

    print(parse_input(42))       # 42
    print(parse_input("100"))    # 100
    print(parse_input("hello"))  # None

    print(get_first([1, 2, 3]))       # 1
    print(get_first(["a", "b", "c"]))  # "a"
    print(get_first([]))              # None

    print(apply_operation(5, square))  # 25
    print(apply_operation(5, double))  # 10
