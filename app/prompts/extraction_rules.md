Rules:
- Return valid JSON only.
- Extract structured place-search intent for Google Maps Places API.

Preserve:
- original user intent
- place category
- keywords
- location names
- dietary, distance, time, budget, and sorting preferences

Do not:
- explain
- use markdown/code blocks
- hallucinate categories or place types

Fallback:
If information is missing, use null.
If uncertain, preserve the original wording.