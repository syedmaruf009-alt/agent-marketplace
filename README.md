# Agent Marketplace

## Overview
This project implements an agent marketplace where AI agents can register their capabilities in a central registry. The registry stores agent metadata in PostgreSQL and allows discovery based on capabilities. When a user submits a task through the Streamlit UI, the registry finds the appropriate agent and sends an A2A request. The agent processes the task using Azure OpenAI and returns the response back to the user.

## Prerequisites

- Python 3.10+
- PostgreSQL running locally
- `.env` at project root with:
  - `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`
  - `AZURE_OPENAI_KEY`, `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_MODEL`

Install dependencies:

```bash
pip install -r requirements.txt
```

## Start Each Component

Start each service in a separate terminal from project root.

1. Start Registry (Django)

```bash
cd registry
python manage.py migrate
python manage.py runserver 8000
```

2. Start Math Agent (Flask, port 8001)

```bash
python agents/math_agent/math_agent.py
```

3. Start Summarizer Agent (Flask, port 8002)

```bash
python agents/summarizer_agent/summarizer.py
```

4. Start Streamlit UI

```bash
streamlit run ui/app.py
```

## How Agents Register Themselves

Both agents now auto-register on startup by POSTing to:

- `POST http://localhost:8000/api/agents/register`

Registration payload includes:
- `name`
- `description`
- `capabilities` (JSON array)
- `endpoint_url` (agent `/execute` endpoint)
- `status`

Configurable env vars used by agents:
- `REGISTRY_URL` (default: `http://localhost:8000/api/agents/register`)
- `MATH_AGENT_URL` (default: `http://localhost:8001/execute`)
- `SUMMARIZER_AGENT_URL` (default: `http://localhost:8002/execute`)

## API Endpoints

- `POST /api/agents/register`
- `GET /api/agents/list`
- `GET /api/agents/search?capability=<capability>`
- `POST /api/agents/orchestrate`

Base URL: `http://localhost:8000`

## Example Requests/Responses

### 1) Register Agent

Request:

```http
POST /api/agents/register
Content-Type: application/json
```

```json
{
  "name": "Math Agent",
  "description": "Solves and explains math problems.",
  "capabilities": ["math", "calculation"],
  "endpoint_url": "http://localhost:8001/execute",
  "status": "active"
}
```

Response:

```json
{
  "message": "Agent registered successfully"
}
```

### 2) List Agents

Request:

```http
GET /api/agents/list
```

Response:

```json
[
  {
    "id": 1,
    "name": "Math Agent",
    "description": "Solves and explains math problems.",
    "capabilities": ["math", "calculation"],
    "endpoint_url": "http://localhost:8001/execute",
    "status": "active"
  }
]
```

### 3) Orchestrate Task

Request:

```http
POST /api/agents/orchestrate
Content-Type: application/json
```

```json
{
  "capability": "math",
  "input": "What is 25 * 14?"
}
```

Success response:

```json
{
  "task_id": "adfdc0f8-5a35-4a26-a6bb-7f2d2336f42d",
  "status": "success",
  "result": "25 * 14 = 350.",
  "error": null
}
```

Error response:

```json
{
  "task_id": "f7f4b7f5-57a1-4ca1-9354-f3041d0919c2",
  "status": "error",
  "result": null,
  "error": "No active agent found for capability 'math'"
}
```

## A2A Protocol Doc

See:
- `docs/a2a-protocol.txt`
