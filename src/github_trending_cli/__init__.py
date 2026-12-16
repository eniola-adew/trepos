import asyncio
from datetime import datetime, timedelta
from typing import Any

import httpx2


async def fetch_repos(limit: int, duration: int) -> Any:
    since = (datetime.now() - timedelta(days=duration)).strftime("%Y-%m-%d")
    query = f"stars:>1000 created:>{since}"
    async with httpx2.AsyncClient() as client:
        response = await client.get(
            "https://api.github.com/search/repositories",
            params={
                "q": query,
                "sort": "stars",
                "order": "desc",
                "per_page": str(limit),
            },
        )
    return response.json()


def main() -> None:
    data = asyncio.run(fetch_repos(10, 7))
    for repo in data.get("items", []):
        print(
            f"{repo['name']}\n{repo['description']}\n⭐️ {repo['stargazers_count']} \n{repo['language']}"
        )
        print()


if __name__ == "__main__":
    main()
