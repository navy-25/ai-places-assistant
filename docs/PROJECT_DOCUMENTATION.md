# AI Places Assistant - Project Documentation

Summary
-------
AI Places Assistant is a small Python application that helps find and extract place information using mapping services (Google Maps) and large language models (LLM). The app builds prompts, sends requests to the LLM/API, and exports results as JSON to the `results/` folder.

Project Structure
-----------------
```text
├── app/
│   ├── main.py              # application entrypoint (CLI / server runner)
│   ├── api/
│   │   └── v1/              # versioned API package (routes, schemas, controllers)
│   │       └── routes.py    # API route definitions (if run as a web service)
│   ├── core/                # configuration, logging, prompt builder
│   ├── prompts/             # extraction rules and example prompts (Markdown)
│   └── services/            # external connectors: llm.py, google_maps.py, orchestrator.py
├── docs/                    # documentation (this file)
├── results/                 # example and output JSON
├── requirements.txt         # Python dependencies
└── scripts/                 # helper scripts (e.g., run.bat)
```

System Requirements
-------------------
- Python 3.10+
- Virtual environment (recommended)
- Internet connection for Google Maps and (unless local) LLM API

Installation
------------
1. Create and activate a virtual environment (Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

Running the Application
-----------------------
- Run the CLI/entrypoint:

```powershell
python app\main.py
```

- If running as an API (FastAPI/Flask), follow the instructions in `app/main.py`.

Configuration
-------------
- `app/core/config.py` contains application settings. Set environment variables for API keys (for example `GOOGLE_MAPS_API_KEY`) before running.
- Avoid duplicate or conflicting settings; keep secrets out of version control.

Local LLM (OLLAMA)
------------------
If using a local OLLAMA instance, set these environment variables before running:

```powershell
$env:OLLAMA_URL = "http://localhost:11434/api/chat"
$env:OLLAMA_MODEL = "qwen2.5:3b-instruct-q4_0"
```

`app/services/llm.py` should use `OLLAMA_URL` and `OLLAMA_MODEL` when available. Verify the wrapper implementation to match the expected payload format (some OLLAMA versions use `messages`, others use `prompt`).

Logging and Debugging
---------------------
- `app/core/logging.py` controls logging format and levels.
- Enable debug in configuration for more verbose output during development.
- Check logs and captured responses in `results/` when troubleshooting.
