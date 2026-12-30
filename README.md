# PR Review Assistant (v0.1.0)

Read-only MCP server. Tools: `list_open_pull_requests`, `get_pull_request_diff`.

## Run
1. `python -m venv .venv` then activate it
2. `pip install -e .[dev]`
3. Copy `.env.example` values into your environment (set `GITHUB_TOKEN`)
4. `pr-review` (starts the server)

## Test
`pytest`
