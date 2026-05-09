from app.core.prompt_builder import load_prompt

SYSTEM_PROMPT = f"""
{load_prompt("place_assistant.md")}

{load_prompt("place_search_examples.md")}

{load_prompt("extraction_rules.md")}

{load_prompt("output_schema.md")}
"""