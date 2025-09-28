from typing import Dict, List, Callable, Any


class EventDispatcher:
    def __init__(self) -> None:
        self._events: Dict[str, List[Callable[[Any], None]]] = {}

    def register_event(self, name: str, handler: Callable[[Any], None]) -> None:
        if name not in self._events:
            self._events[name] = []
        self._events[name].append(handler)

    def dispatch_event(self, name: str, data: Any) -> None:
        handlers = self._events.get(name, [])
        for handler in handlers:
            handler(data)


# Приклад використання
if __name__ == "__main__":
    dispatcher = EventDispatcher()

    def on_message(data: str):
        print(f"Отримано повідомлення: {data}")

    dispatcher.register_event("message", on_message)
    dispatcher.dispatch_event("message", "Привіт!")
