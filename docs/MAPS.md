# Maps Integration — Guide

Summary
-------
This document describes the Google Maps integration implemented in `services/google_maps.py`, how to configure the API key, example requests, and where results are stored (`results/google_maps.json`).

API configuration
-----------------
- Obtain a Google Maps Platform API key and enable the required services (Places API, Geocoding API, Maps JavaScript API) as needed.
- Store the key in an environment variable: `GOOGLE_MAPS_API_KEY`.

Example environment configuration (Windows PowerShell):

```powershell
$env:GOOGLE_MAPS_API_KEY = "YOUR_KEY"
```

Usage of `services/google_maps.py`
---------------------------------
- The file `services/google_maps.py` contains helper functions to search for places, fetch place details, and format results.
- Commonly used functions:
    - `search_places(query, location=None, radius=None, limit=10)` — search for places by query.
    - `get_place_details(place_id)` — fetch full details for a place ID.

Example usage
-------------
```python
from services.google_maps import search_places, get_place_details

results = search_places("museum jakarta", limit=5)
for r in results:
        print(r.get("name"), r.get("place_id"))

# get details
details = get_place_details(results[0]["place_id"])
print(details.get("formatted_address"))
```

Output and storage
------------------
- Search/extraction results are typically saved to `results/google_maps.json`.
- JSON format depends on `services/google_maps.py` and `prompts/output_schema.md`.

Example `results/google_maps.json` (summary):

```json
[
    {
        "name": "Museum Nasional",
        "place_id": "ChIJ...",
        "address": "Jl. Medan Merdeka Barat, Jakarta Pusat",
        "lat": -6.1731,
        "lng": 106.8283
    }
]
```

Rate limits & quotas
--------------------
- Google Maps APIs enforce daily and per-second limits. Monitor usage in the Google Cloud Console.
- Implement retries and exponential backoff in `services/google_maps.py` to handle 429 and 5xx responses.

Troubleshooting
---------------
- 403 / REQUEST_DENIED: verify the API key and enabled APIs.
- 429: reduce request rate or implement exponential backoff.
- Empty data: check query parameters (location/radius) and request correctness.

Security
--------
- Do not commit API keys to version control. Use environment variables or a secret manager.

Notes for local LLM integration (OLLAMA)
---------------------------------------
If your pipeline uses a local LLM (e.g., OLLAMA) for extraction or post-processing, set `OLLAMA_URL` and `OLLAMA_MODEL` in the environment. See `docs/LLM_LOCAL.md` for example payloads and connection troubleshooting.

Next steps
----------
- Add unit tests for `services/google_maps.py` covering success and error scenarios.
- Document the mapping to `prompts/output_schema.md` so LLM output conforms to the Maps data schema.
