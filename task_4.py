from typing import List, TypeVar, Optional

T = TypeVar('T')


def get_first(items: List[T]) -> Optional[T]:
    """
    Повертає перший елемент списку або None, якщо список порожній.
    """
    if items:
        return items[0]
    return None


# Приклади використання
print(get_first([1, 2, 3]))       # 1
print(get_first(["a", "b", "c"]))  # "a"
print(get_first([]))              # None
