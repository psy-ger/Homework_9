import asyncio
from typing import Dict, Any, Awaitable


class AsyncFetcher:
    async def fetch(self, url: str) -> Awaitable[Dict[str, Any]]:
        # Заглушка: імітація асинхронного HTTP-запиту
        await asyncio.sleep(1)
        return {"url": url, "status": 200, "data": "fake response"}

# Приклад використання


async def main():
    fetcher = AsyncFetcher()
    result = await fetcher.fetch("https://example.com/api")
    print(result)

if __name__ == "__main__":
    asyncio.run(main())
