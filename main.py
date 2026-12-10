import os
from pathlib import Path

STORY = (
    "Green in staging, my Friday 4:59 PM deploy dropped the users table "
    "in prod—and the restore console lists every nightly backup since "
    "2023 as 0 bytes."
)


def validate_story(text: str) -> str:
    """Validate that the story is a single UTF-8 sentence within 1-200 chars."""
    if not isinstance(text, str):
        raise ValueError("Story must be a string.")
    if "\n" in text or "\r" in text:
        raise ValueError("Story must be a single line.")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"Story length must be 1-200 chars, got {len(text)}.")
    if not text.endswith((".", "!", "?")):
        raise ValueError("Story must end with sentence punctuation.")
    for sep in (". ", "! ", "? "):
        if sep in text:
            raise ValueError("Story must be a single sentence.")
    return text


def main() -> None:
    """Write the validated one-sentence developer horror story to entry.txt."""
    story = validate_story(STORY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(story + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
