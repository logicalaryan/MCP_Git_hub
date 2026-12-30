"""Creates the MCP server and registers the tools."""
from mcp.server.fastmcp import FastMCP

from pr_review.tools.pull_requests import get_pull_request_diff, list_open_pull_requests

mcp = FastMCP("pr-review-assistant")
mcp.tool()(list_open_pull_requests)
mcp.tool()(get_pull_request_diff)


def main() -> None:
    mcp.run()


if __name__ == "__main__":
    main()
