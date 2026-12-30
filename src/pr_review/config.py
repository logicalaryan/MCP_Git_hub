"""Reads settings from environment variables."""
import os
from pathlib import Path


def _load_env_file() -> None:
    """Load KEY=VALUE lines from the project .env file. Real environment values win."""
    path = Path(__file__).resolve().parents[2] / ".env"
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        value = value.strip().strip(chr(34)).strip(chr(39))
        if value:
            os.environ.setdefault(key.strip(), value)


_load_env_file()


def get_token() -> str:
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if not token:
        raise RuntimeError("GITHUB_TOKEN is not set. Add it to your environment.")
    return token


def get_api_url() -> str:
    return os.environ.get("GITHUB_API_URL", "https://api.github.com").rstrip("/")


def get_max_diff_chars() -> int:
    return int(os.environ.get("MAX_DIFF_CHARS", "50000"))
