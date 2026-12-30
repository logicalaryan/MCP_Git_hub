"""All GitHub API calls live here."""
import httpx

from pr_review import config


class GitHubError(Exception):
    """Simple, readable error for tool users."""


def _headers(accept: str) -> dict:
    return {
        "Authorization": f"Bearer {config.get_token()}",
        "Accept": accept,
        "X-GitHub-Api-Version": "2022-11-28",
    }


def _raise_friendly(resp: httpx.Response) -> None:
    if resp.status_code in (401, 403):
        hint = " (rate limit reached)" if resp.headers.get("x-ratelimit-remaining") == "0" else ""
        raise GitHubError(f"GitHub refused the request{hint}. Check the token and its permissions.")
    if resp.status_code == 404:
        raise GitHubError("Not found. Check the owner, repo, PR number, and token access.")
    if resp.status_code >= 400:
        raise GitHubError(f"GitHub error {resp.status_code}.")


async def fetch_open_pull_requests(owner: str, repo: str, client: httpx.AsyncClient | None = None) -> list[dict]:
    url = f"{config.get_api_url()}/repos/{owner}/{repo}/pulls"
    own = client is None
    client = client or httpx.AsyncClient(timeout=20)
    try:
        resp = await client.get(
            url, params={"state": "open", "per_page": 50},
            headers=_headers("application/vnd.github+json"),
        )
        _raise_friendly(resp)
        return resp.json()
    finally:
        if own:
            await client.aclose()


async def fetch_pull_request_diff(owner: str, repo: str, number: int, client: httpx.AsyncClient | None = None) -> str:
    url = f"{config.get_api_url()}/repos/{owner}/{repo}/pulls/{number}"
    own = client is None
    client = client or httpx.AsyncClient(timeout=20)
    try:
        resp = await client.get(url, headers=_headers("application/vnd.github.v3.diff"))
        _raise_friendly(resp)
        return resp.text
    finally:
        if own:
            await client.aclose()
