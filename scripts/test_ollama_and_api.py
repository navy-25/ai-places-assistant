import os
import requests
import sys

# Simple test script for OLLAMA and local FastAPI

OLLAMA_URL = os.getenv("OLLAMA_URL")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

if not OLLAMA_URL or not OLLAMA_MODEL:
    print("Please set OLLAMA_URL and OLLAMA_MODEL environment variables.")
    sys.exit(2)

print(f"Testing OLLAMA at {OLLAMA_URL} with model {OLLAMA_MODEL}")

payload = {
    "model": OLLAMA_MODEL,
    "messages": [{"role": "user", "content": "Say hello"}]
}

try:
    r = requests.post(OLLAMA_URL, json=payload, timeout=10)
    r.raise_for_status()
    print("OLLAMA responded with status", r.status_code)
    try:
        data = r.json()
        print("OLLAMA response JSON keys:", list(data.keys()))
    except ValueError:
        print("OLLAMA did not return JSON")
        print(r.text[:1000])
        sys.exit(3)
except requests.RequestException as e:
    print("Failed to contact OLLAMA:", e)
    sys.exit(3)

# Test the local API endpoint
print("Testing local API /api/v1/search endpoint")
try:
    resp = requests.post(API_URL + "/api/v1/search", files={"query": (None, "best ramen near Surabaya")}, timeout=10)
    resp.raise_for_status()
    data = resp.json()
    print("API responded, success:", data.get("success"))
    print("Returned keys:", list(data.keys()))
except requests.RequestException as e:
    print("Failed to contact local API:", e)
    sys.exit(4)

print("All checks passed")
