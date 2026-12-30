"""Reads settings from environment variables."""
import os


def get_token() -> str:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        raise RuntimeError("GITHUB_TOKEN is not set. Add it to your environment.")
    return token


def get_api_url() -> str:
    return os.environ.get("GITHUB_API_URL", "https://api.github.com").rstrip("/")


def get_max_diff_chars() -> int:
    return int(os.environ.get("MAX_DIFF_CHARS", "50000"))
