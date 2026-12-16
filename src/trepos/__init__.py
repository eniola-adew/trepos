import asyncio
import sys
from datetime import datetime, timedelta
from typing import Any

import click
import httpx2


async def fetch_repos(limit: int = 10, duration: int = 7) -> Any:
    since = (datetime.now() - timedelta(days=duration)).strftime("%Y-%m-%d")
    query = f"stars:>100 created:>{since}"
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
@click.option("--limit", default=10)
@click.option("--days", default=7)
def list(limit: int, days: int) -> None:
    """List trending repositories."""
    click.echo(f"Listing {limit} repos from the last {days} days.")
    data = asyncio.run(fetch_repos(limit, days))
    for repo in data.get("items", []):
        print(
            f"{repo['name']}\n{repo['description']}\n⭐️ {repo['stargazers_count']} \n{repo['language']}\n"
        )


@trepos.command()
@click.pass_context
def repl(ctx):
    """Start an interactive shell."""
    import click_repl

    click_repl.repl(ctx)


def main():
    if len(sys.argv) == 1:
        sys.argv.append("repl")
    trepos()


if __name__ == "__main__":
    main()
