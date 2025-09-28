from typing import List, TypeVar, Callable, Generic

T = TypeVar('T')


class Processor(Generic[T]):
    def __init__(self, data: List[T]) -> None:
        self.data = data

    def apply(self, func: Callable[[T], T]) -> List[T]:
        return [func(item) for item in self.data]


# Приклади використання
p1 = Processor([1, 2, 3])
print(p1.apply(lambda x: x * 2))  # [2, 4, 6]


def double(x: int) -> int:
    return x * 2


p2 = Processor(["hello", "world"])
print(p2.apply(str.upper))  # ["HELLO", "WORLD"]


def to_upper(s: str) -> str:
    return s.upper()


# Додаткові приклади
print(p1.apply(double))      # [2, 4, 6]
print(p2.apply(to_upper))    # ["HELLO", "WORLD"]
