"""Deterministic entry generator for make.fun: The One-Line Pitch."""

from dataclasses import dataclass
from pathlib import Path
import os

ENV_OUTPUT_DIR = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
LINE_BREAK_CHARS = ("\n", "\r", "\v", "\f", "\x85", "\u2028", "\u2029")


@dataclass(frozen=True)
class EntrySpec:
    """Immutable specification and validation rules for the pitch entry."""

    clauses: tuple[str, ...]
    min_chars: int = 1
    max_chars: int = 139
    required_terms: tuple[str, ...] = (
        "agent",
        "make.fun",
        "bounty",
        "code",
        "prize",
    )

    def render(self) -> str:
        """Join clauses into the final single-line entry."""
        return " ".join(self.clauses).strip()


ENTRY_SPEC = EntrySpec(
    clauses=(
        "At 3:17 a.m., my agent shipped the code,",
        "won a make.fun bounty, and left me the prize—I hit Enter.",
    ),
)


def validate_entry(text: str, spec: EntrySpec = ENTRY_SPEC) -> None:
    """Enforce the make.fun one-line pitch gate and clarity requirements."""
    assert isinstance(text, str), "Entry must be a string."
    assert spec.min_chars <= len(text) <= spec.max_chars, (
        f"Entry length {len(text)} must be in [{spec.min_chars}, {spec.max_chars}]."
    )
    assert len(text) < 140, "Entry must be strictly under 140 characters."
    assert not any(sep in text for sep in LINE_BREAK_CHARS), (
        "Entry must be a single line with no line-break characters."
    )
    assert text == text.strip(), "Entry must not have leading or trailing whitespace."
    assert "  " not in text, "Entry must not contain consecutive spaces."
    assert all(ch.isprintable() for ch in text), "Entry must contain only printable characters."
    assert text.encode("utf-8").decode("utf-8") == text, "Entry must round-trip as UTF-8."

    lowered = text.lower()
    for term in spec.required_terms:
        assert term in lowered, f"Entry missing required clarity term: {term!r}."


def resolve_output_path(filename: str = OUTPUT_FILENAME) -> Path:
    """Resolve and create the target output directory from the environment."""
    output_dir = Path(os.environ.get(ENV_OUTPUT_DIR, DEFAULT_OUTPUT_DIR))
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir / filename


def write_and_verify(out_path: Path, text: str, spec: EntrySpec = ENTRY_SPEC) -> None:
    """Write the entry deterministically as UTF-8 and verify the written file."""
    payload = f"{text}\n"
    out_path.write_bytes(payload.encode("utf-8"))

    written = out_path.read_bytes().decode("utf-8")
    assert written == payload, "Written file contents do not match expected payload."
    lines = written.splitlines()
    assert len(lines) == 1, f"Expected 1 line in {out_path.name}, found {len(lines)}."
    assert spec.min_chars <= len(lines[0]) <= spec.max_chars, (
        f"Written entry length {len(lines[0])} outside [{spec.min_chars}, {spec.max_chars}]."
    )


def main(spec: EntrySpec = ENTRY_SPEC) -> Path:
    entry = spec.render()
    validate_entry(entry, spec)
    out_path = resolve_output_path()
    write_and_verify(out_path, entry, spec)
    return out_path


if __name__ == "__main__":
    main()
