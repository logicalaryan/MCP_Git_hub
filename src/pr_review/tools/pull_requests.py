"""Tools: list_open_pull_requests, get_pull_request_diff."""
from pr_review import config
from pr_review.github import client


async def list_open_pull_requests(owner: str, repo: str) -> list[dict]:
    """List open pull requests of a GitHub repository."""
    prs = await client.fetch_open_pull_requests(owner, repo)
    return [
        {
            "number": p["number"],
            "title": p["title"],
            "author": (p.get("user") or {}).get("login", "unknown"),
            "url": p["html_url"],
        }
        for p in prs
    ]


async def get_pull_request_diff(owner: str, repo: str, number: int) -> str:
    """Get the code changes (diff) of one pull request."""
    diff = await client.fetch_pull_request_diff(owner, repo, number)
    limit = config.get_max_diff_chars()
    if len(diff) > limit:
        return diff[:limit] + f"\n\n[Diff cut: showing first {limit} characters]"
    return diff
