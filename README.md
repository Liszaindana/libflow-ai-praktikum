# LibFlow AI Application

This folder contains the runnable FastAPI application for the LibFlow AI project. For the complete project overview, architecture, and feature descriptions, see the [repository README](../README.md).

## Main components

- `app/agent/` defines the LangGraph agent, tool schemas, policy retrieval, and deterministic guardrails.
- `app/services/` contains library and room business operations, database transactions, idempotency, approval queues, and PDF generation.
- `app/db/` creates and seeds the SQLite database.
- `app/mcp_server/` exposes library operations through an MCP server.
- `app/observability/` records execution steps and metrics.
- `app/web/` contains the browser interface.
- `tests/` covers tool dispatch, guardrails, service behavior, and reliability rules.

## Run the application

From this directory, install the project and start the local server:

```powershell
uv venv
uv pip install -e ".[dev]"
uv run python -m app.main
```

Open `http://127.0.0.1:8000` in a browser. The **Chat**, **Catalog**, and **Control** tabs provide the agent conversation, library data, and approval/observability views.

## Run tests

```powershell
uv run pytest -v
```
