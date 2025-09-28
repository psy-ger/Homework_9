from typing import TypedDict, Protocol, Optional, Dict


class User(TypedDict):
    id: int
    name: str
    is_admin: bool


class UserDatabase(Protocol):
    def get_user(self, user_id: int) -> Optional[User]:
        ...

    def save_user(self, user: User) -> None:
        ...


class InMemoryUserDB:
    def __init__(self) -> None:
        self._users: Dict[int, User] = {}

    def get_user(self, user_id: int) -> Optional[User]:
        return self._users.get(user_id)

    def save_user(self, user: User) -> None:
        self._users[user["id"]] = user


# Приклад використання
if __name__ == "__main__":
    db = InMemoryUserDB()
    db.save_user({"id": 1, "name": "Alice", "is_admin": False})
    print(db.get_user(1))  # {"id": 1, "name": "Alice", "is_admin": False}
    print(db.get_user(2))  # None
