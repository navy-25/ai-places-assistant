# Local LLM — Usage Guide

Purpose
-------
This document describes options for running an LLM locally (self‑hosted), integration with `services/llm.py`, and basic troubleshooting.

Ollama configuration (local) — install & run model qwen2.5:3b-instruct-q4_0
---------------------------------------------------------------------------

1. Install Ollama
    - Use the official installer for your platform (macOS, Windows, Linux) or Homebrew on macOS:
      ```bash
      brew install ollama
      ```
    - If not using Homebrew, download the official installer for your platform and follow the installation instructions.

2. Pull the model qwen2.5:3b-instruct-q4_0
     ```bash
     ollama pull qwen2.5:3b-instruct-q4_0
     ```

3. Run the local API service (daemon)
    - Start the local API server (default port 11434). Adjust the port if needed:
      ```bash
      ollama serve --port 11434
      ```
    - Once running, the chat endpoint is usually available at:
      ```
      http://localhost:11434/api/chat
      ```

4. Set environment variables (PowerShell and bash examples)
    - PowerShell:
      ```powershell
      $env:OLLAMA_URL = "http://localhost:11434/api/chat"
      $env:OLLAMA_MODEL = "qwen2.5:3b-instruct-q4_0"
      ```
    - Bash (Linux/macOS):
      ```bash
      export OLLAMA_URL="http://localhost:11434/api/chat"
      export OLLAMA_MODEL="qwen2.5:3b-instruct-q4_0"
      ```

5. Example HTTP call to the chat endpoint (curl)
     ```bash
     curl -sS -X POST "$OLLAMA_URL" \
        -H "Content-Type: application/json" \
        -d '{
            "model": "'"$OLLAMA_MODEL"'",
            "messages": [{"role":"user","content":"Write a short summary about Monas."}]
        }'
     ```

Notes
- Adjust the model name and request parameters if Ollama or the API changes.
- Ensure machine resources (CPU/RAM) are sufficient for qwen2.5:3b-instruct-q4_0; 3B models use less than larger models but still require adequate memory and storage.
- Secure access to the endpoint if exposed on a public network.

Integration with `services/llm.py`
---------------------------------
Open `app/services/llm.py` to see the functions used by the project. Ensure the wrapper functions support:
- Sending prompts and parameters (temperature, max_tokens, stop)
- Handling timeouts and retries
- Returning text results or structured objects according to the internal contract

Short contract (input/output)
- Input: dictionary {"prompt": str, "temperature": float, "max_tokens": int, ...}
- Successful output: {"text": str, "usage": {...}} or a JSON structure matching the prompt/output schema in `prompts/output_schema.md`
- Error: raise `RuntimeError` or a custom exception handled by `orchestrator.py`

Useful environment variables
- LLM_LOCAL_URL - base URL for local LLM (e.g. `http://localhost:11434`)
- LLM_API_KEY - if the local LLM or server requires a key
- LLM_TIMEOUT - timeout (seconds) for calls

OLLAMA-specific environment variables
-------------------------------------
- `OLLAMA_URL` - local Ollama API endpoint (e.g. `http://localhost:11434/api/chat`)
- `OLLAMA_MODEL` - default model to use (e.g. `qwen2.5:3b-instruct-q4_0`)

Example environment variables (Windows PowerShell):
```powershell
$env:OLLAMA_URL = "http://localhost:11434/api/chat"
$env:OLLAMA_MODEL = "qwen2.5:3b-instruct-q4_0"
```