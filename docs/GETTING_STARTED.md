# Getting Started — Run & Test (API + OLLAMA Local)

This document explains how to run the FastAPI server (with Swagger UI) and how to verify that your local OLLAMA LLM is running and responding.

Prerequisites
-------------
- Python 3.10+
- Virtual environment with dependencies installed (`pip install -r requirements.txt`).
- OLLAMA running locally and accessible (e.g. `http://localhost:11434/api/chat`).

Start the FastAPI server (uvicorn)
---------------------------------
From the repository root (Windows PowerShell):

```powershell
# activate venv if you have created one
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# run uvicorn pointing to the FastAPI app in app.main:app
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

- Swagger UI will be available at: http://127.0.0.1:8000/docs
- OpenAPI JSON at: http://127.0.0.1:8000/openapi.json

Ensure OLLAMA is running
------------------------
- Confirm OLLAMA is serving a compatible API. For example, the project expects `OLLAMA_URL` to accept a POST with the body containing `model` and `messages` fields and returns JSON with `message.content`.
- Example environment variables (PowerShell):

```powershell
$env:OLLAMA_URL = "http://localhost:11434/api/chat"
$env:OLLAMA_MODEL = "qwen2.5:3b-instruct-q4_0"
$env:OLLAMA_TIMEOUT = "30"
```

Quick connectivity tests
------------------------
1) Test OLLAMA endpoint with curl / PowerShell Invoke-RestMethod:

```powershell
# simple ping-ish request (adjust payload for your OLLAMA version)
$body = @{ model = $env:OLLAMA_MODEL; messages = @(@{ role = 'user'; content = 'Hello' }) } | ConvertTo-Json
Invoke-RestMethod -Uri $env:OLLAMA_URL -Method Post -Body $body -ContentType 'application/json'
```

2) Test the API endpoint using Swagger or curl:

```powershell
# Using curl style via PowerShell (Form data)
curl -X POST "http://127.0.0.1:8000/api/v1/search" -F "query=best ramen near Surabaya"
```

Automated test script
---------------------
There is a small script `scripts/test_ollama_and_api.py` that performs two checks:
1. Calls the OLLAMA URL with a minimal payload to ensure it's responding.
2. Calls the local FastAPI `/api/v1/search` endpoint to ensure end-to-end functionality.

Run it from the repo root:

```powershell
python scripts\test_ollama_and_api.py
```

If the script prints success messages, you're good to go.

Troubleshooting
---------------
- If OLLAMA returns 4xx/5xx: check OLLAMA logs and the payload shape.
- If the API returns errors: check application logs (console output where uvicorn runs) and ensure environment variables are set.
- If JSON parsing fails: verify `docs/PROMPTS_EN.md`, `app/prompts/*` and that the LLM returns plain JSON per `extraction_rules.md`.

Next steps
----------
- Add a health endpoint for OLLAMA in `app/services/llm.py` to proactively check connectivity.
- Add unit tests that mock OLLAMA responses to assert failure and success cases.
