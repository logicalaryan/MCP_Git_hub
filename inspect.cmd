@echo off
cd /d "%~dp0"
npx @modelcontextprotocol/inspector --config inspector.config.json --server pr-review
