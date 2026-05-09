import os
import json
import requests

from app.core.config import settings
from app.core.prompts import SYSTEM_PROMPT
from app.core.logging import get_logger

# Logging setup
logger = get_logger(__name__)

OLLAMA_URL      = settings.OLLAMA_URL
OLLAMA_MODEL    = settings.OLLAMA_MODEL
OLLAMA_TIMEOUT  = settings.OLLAMA_TIMEOUT

def extract_search_intent(user_query: str):
    prompt = f"""
Extract structured search intent from the following query.
User Query: {user_query}
"""
    logger.debug("Prompt length: %s", len(SYSTEM_PROMPT))
    payload = {
        "model": OLLAMA_MODEL,
        "messages": [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user", 
                "content": prompt
            },
        ],
        "format": "json",
        "stream": False,
    }

    logger.debug("Sending intent extraction request to %s with model=%s", OLLAMA_URL, OLLAMA_MODEL)

    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=OLLAMA_TIMEOUT)
    except requests.RequestException:
        logger.exception("Request to LLM failed")
        raise

    logger.debug("LLM response status: %s", response.status_code)

    try:
        data = response.json()
        
        content = data["message"]["content"]
        content = content.strip()
        if content.startswith("```"):
            content = content.split("```")[1]
            content = content.replace("json", "", 1).strip()
    except ValueError:
        logger.exception("Failed to decode response")
        raise

    logger.debug("LLM returned content (truncated): %s", content[:2000])

    try:
        result = json.loads(content)
    except json.JSONDecodeError:
        logger.exception("Failed to parse JSON content from LLM")
        raise

    logger.info("Extracted intent for query: %s -> %s", user_query, {k: result.get(k) for k in ("keyword", "place_type")})
    return result