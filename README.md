# AI Places Assistant

A small Python app that extracts place-search intent from user queries and searches Google Maps. Supports local LLMs (e.g. Ollama) or external LLM APIs.

Quick start
-----------
1. Create and activate a virtual environment (PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Set environment variables (example for Ollama):

```powershell
$env:OLLAMA_URL = "http://localhost:11434/api/chat"
$env:OLLAMA_MODEL = "qwen2.5:3b-instruct-q4_0"
$env:GOOGLE_MAPS_API_KEY = "YOUR_KEY"
```

3. Run the API (Swagger UI available):

```powershell
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Documentation
-------------
See the `docs/` folder for detailed guides:
- `GETTING_STARTED.md` — how to run and test the API and Ollama.
- `LLM_LOCAL.md` — local LLM (Ollama) setup and usage.
- `MAPS.md` — Google Maps integration details.
- `PROMPTS_EN.md` — prompt files explanation and editing guidance.

Small utilities
---------------
- `scripts/test_ollama_and_api.py` — quick script to validate Ollama and local API connectivity.
