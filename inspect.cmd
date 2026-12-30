@echo off
cd /d "%~dp0"
npx @modelcontextprotocol/inspector .venv\Scripts\python -m pr_review.server
