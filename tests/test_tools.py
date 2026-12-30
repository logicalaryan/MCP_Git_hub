import pytest

from pr_review.tools import pull_requests


async def test_list_open_pull_requests(monkeypatch):
    async def fake(owner, repo):
        return [{"number": 1, "title": "Fix", "user": {"login": "sam"}, "html_url": "u", "extra": 1}]
    monkeypatch.setattr(pull_requests.client, "fetch_open_pull_requests", fake)
    result = await pull_requests.list_open_pull_requests("o", "r")
    assert result == [{"number": 1, "title": "Fix", "author": "sam", "url": "u"}]


async def test_diff_is_cut_when_too_big(monkeypatch):
    async def fake(owner, repo, number):
        return "x" * 100
    monkeypatch.setattr(pull_requests.client, "fetch_pull_request_diff", fake)
    monkeypatch.setenv("MAX_DIFF_CHARS", "10")
    result = await pull_requests.get_pull_request_diff("o", "r", 1)
    assert result.startswith("x" * 10) and "Diff cut" in result


async def test_diff_small_is_unchanged(monkeypatch):
    async def fake(owner, repo, number):
        return "diff text"
    monkeypatch.setattr(pull_requests.client, "fetch_pull_request_diff", fake)
    assert await pull_requests.get_pull_request_diff("o", "r", 1) == "diff text"


def test_missing_token_gives_clear_error(monkeypatch):
    from pr_review import config
    monkeypatch.delenv("GITHUB_TOKEN", raising=False)
    with pytest.raises(RuntimeError, match="GITHUB_TOKEN"):
        config.get_token()
