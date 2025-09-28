from typing import Union, Optional


def parse_input(value: Union[int, str]) -> Optional[int]:
    """
    Приймає число або рядок, повертає ціле число або None, якщо конвертація неможлива.
    """
    if isinstance(value, int):
        return value
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


# Приклади використання
print(parse_input(42))       # 42
print(parse_input("100"))    # 100
print(parse_input("hello"))  # None
