import asyncio
from datetime import datetime, timedelta
from typing import Any

import click
import httpx2


async def fetch_repos(limit: int = 10, duration: int = 7) -> Any:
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


@click.group()
def trepos() -> None:
    """A CLI application that shows trending github repositories."""


@trepos.command()
@click.option("--limit", default=10, help="Number of repositories to show.")
@click.option(
    "--days", default=7, help="Number of days to look back for trending repos."
)
def list(limit: int, days: int) -> None:
    """List trending repositories."""
    data = asyncio.run(fetch_repos(limit, days))
    for repo in data.get("items", []):
        print(
            f"{repo['name']}\n{repo['description']}\n⭐️ {repo['stargazers_count']} \n{repo['language']}\n"
        )


if __name__ == "__main__":
    trepos(prog_name="trepos")
