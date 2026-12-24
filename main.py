"""Deterministic entry generator for make.fun: The One-Line Pitch."""

from pathlib import Path
import os

ENV_VAR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 139

TAGLINE_PARTS = (
    "At 3:17 a.m., my agent shipped the code,",
    "won a make.fun bounty, and left me the prize—I hit Enter.",
)


def build_tagline() -> str:
    """Assemble the single-line pitch entry."""
    return " ".join(TAGLINE_PARTS).strip()


def validate_tagline(text: str) -> None:
    """Enforce the make.fun one-line pitch competition gate."""
    assert isinstance(text, str), "Entry must be a string."
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"Entry length {len(text)} out of range [{MIN_CHARS}, {MAX_CHARS}]."
    )
    assert "\n" not in text and "\r" not in text, "Entry must be a single line."
    assert text == text.strip(), "Entry must not have leading or trailing whitespace."
    assert text.encode("utf-8").decode("utf-8") == text, "Entry must be valid UTF-8."


def resolve_output_path() -> Path:
    """Resolve output directory from environment and return entry file path."""
    target_dir = Path(os.environ.get(ENV_VAR, DEFAULT_OUTPUT_DIR))
    target_dir.mkdir(parents=True, exist_ok=True)
    return target_dir / OUTPUT_NAME


def main() -> None:
    tagline = build_tagline()
    validate_tagline(tagline)
    out_path = resolve_output_path()
    out_path.write_text(f"{tagline}\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
