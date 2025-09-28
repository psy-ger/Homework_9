from typing import Final, Dict, Any
from typing import final
from abc import ABC, abstractmethod


@final
class Config:
    pass


class BaseRepository(ABC):
    @abstractmethod
    def save(self, data: Dict[str, Any]) -> None:
        pass


class SQLRepository(BaseRepository):
    def save(self, data: Dict[str, Any]) -> None:
        print(f"Saving to SQL: {data}")


# Приклад використання
if __name__ == "__main__":
    repo = SQLRepository()
    repo.save({"name": "Product1", "price": 10.5})
