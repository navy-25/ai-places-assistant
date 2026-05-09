from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def load_prompt(path: str):
    full_path = BASE_DIR / "prompts" / path
    with open(full_path, "r", encoding="utf-8") as f:
        return f.read()