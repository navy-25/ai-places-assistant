# Prompts (English) - Purpose and Editing Guide

This document explains the files in `app/prompts/`, what each file is for, how they are used by the application, and guidelines for safely editing them.

Files covered
-------------
- `extraction_rules.md` — rules and constraints the assistant must follow when producing structured output.
- `output_schema.md` — the JSON schema that defines the exact shape and allowed values for the assistant's output.
- `place_assistant.md` — a short system/instruction prompt that describes the assistant role and the attributes to extract.
- `place_search_examples.md` — example user inputs and the corresponding expected structured outputs.

Purpose and runtime usage
-------------------------
The files in `app/prompts/` are source artifacts used to build prompts sent to the LLM. They are not executed code, but they directly affect model behaviour and output validation.

Typical flow:
1. The application reads these markdown files (usually via `app/core/prompt_builder.py` or similar) to build a prompt payload.
2. The prompt is sent to the LLM wrapper in `app/services/llm.py` (local OLLAMA or external provider).
3. The LLM's response is parsed and validated against the `output_schema.md` before being used to call external services (e.g., Google Maps) or returned to the caller.

File-by-file notes (English)
----------------------------
- `extraction_rules.md`
  - Purpose: lists rules, constraints and hard requirements for the LLM output (for example: "Return valid JSON only", "Do not explain", "Fallback: null if missing").
  - How it is used: included in the system or assistant instructions so the model knows strict formatting and behavioral constraints.
  - Editing guidance:
    - Keep rules short and unambiguous.
    - Prefer prescriptive phrasing ("Return valid JSON only.") rather than suggestions.
    - When adding rules, consider how they interact with the schema in `output_schema.md`.
    - Avoid including implementation details (e.g., how your Python code parses JSON).
  - Danger signs if changed incorrectly: models start returning text or markdown instead of raw JSON; downstream JSON parsing will fail.

- `output_schema.md`
  - Purpose: defines the exact JSON structure the application expects from the LLM (field names, allowed values, nested objects).
  - How it is used: validated at runtime; used to map LLM output to internal data structures and to determine which Google Maps API calls to make.
  - Editing guidance:
    - Use explicit field names and allowed value lists where possible.
    - If you change a field name or type, update all code paths that read the field (e.g., `orchestrator.py`, `services/google_maps.py`).
    - Keep backward-compatibility in mind: prefer adding optional fields with `null` as a fallback instead of renaming.
    - Maintain a canonical example in `place_search_examples.md` to reflect schema changes.
  - Validation: implement or update a small validator in code (JSON Schema or custom checks) to fail early if the LLM output deviates.

- `place_assistant.md`
  - Purpose: high-level assistant role and extraction goals (what attributes to extract from the user's query).
  - How it is used: typically used as the system or instruction prompt at the top of the prompt stack.
  - Editing guidance:
    - Be concise and list the attributes the model should extract.
    - Avoid repeating rules that are already in `extraction_rules.md`; instead, reference the rules file if needed.
    - If you add supported place categories, ensure they match the categories in `output_schema.md`.

- `place_search_examples.md`
  - Purpose: provide concrete input-output examples to guide the model (few-shot examples). Examples help align the model to produce valid JSON and respect the schema.
  - How it is used: appended to the prompt as examples; the more representative the examples, the more reliable the LLM behaviour.
  - Editing guidance:
    - Provide diverse examples covering different locales, languages, edge cases (missing info, ambiguous queries).
    - Make sure example outputs strictly follow `output_schema.md` and `extraction_rules.md` (no explanatory text, no markdown fences).
    - Use natural user queries followed by the canonical JSON output.

Prompt engineering best practices
--------------------------------
- Keep system-level constraints (strict formatting and "return JSON only") in `extraction_rules.md` so they are always included.
- Use `place_search_examples.md` to show edge cases and ambiguous inputs; these examples reduce hallucination.
- Keep the output schema authoritative. When in doubt, update the schema and examples together.
- Test after edits: always run a quick end-to-end test with the LLM (or a mock) to ensure the model still returns valid JSON.

Integration notes
-----------------
- `app/services/llm.py` should read the chosen prompt files and assemble the final payload. If you use OLLAMA local, ensure `OLLAMA_URL`/`OLLAMA_MODEL` are read from environment variables (see `docs/LLM_LOCAL.md`).
- `app/core/prompt_builder.py` (or similar) should be the single place that knows how to combine these markdown pieces. Keep file reading and prompt templating logic centralized.
- The orchestrator should validate LLM output against `output_schema.md` before calling `services/google_maps.py`.

Testing and validation
----------------------
- Add unit tests that:
  - Build a prompt from the files and assert it contains required fragments (rules + schema reference + examples).
  - Mock the LLM response with both valid and invalid JSON and confirm the validator behaves correctly.
- Suggested quick test script (pseudo-code):

  - Load prompts, send a small query to local OLLAMA (or a test stub), parse response, and assert JSON keys/types.

Editing workflow and safety
---------------------------
- When editing prompt files:
  1. Update `output_schema.md` first (if changing schema).
  2. Update `place_search_examples.md` to reflect new schema.
  3. Update `extraction_rules.md` if any formatting constraints changed.
  4. Run the integration test or a local run to verify behavior.
- Keep prompt files in version control. Use small commits and include examples in commit messages.

Notes on multilingual content
----------------------------
- The files in `app/prompts/` may contain language-specific examples. If you support multiple languages, prefer adding localized example files (e.g., `place_search_examples.id.md`) and load examples appropriate to the incoming query language.

Where to look in the codebase
-----------------------------
- Prompt building: `app/core/prompt_builder.py` (or similar). Search for code that reads `app/prompts/`.
- LLM wrapper: `app/services/llm.py`.
- Orchestration: `app/services/orchestrator.py`.

Completion note
---------------
This `docs/PROMPTS_EN.md` file explains the purpose and safe editing practices for the prompt assets in `app/prompts/`. If you want, I can:
- Add a `.env.example` and a tiny `scripts/test_prompt.py` that runs a single test against your local OLLAMA (if available).
- Generate JSON Schema (machine-readable) from `output_schema.md`.

