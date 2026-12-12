"""Emit one deadpan real-life error message for the harness."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 180

ENTRY = (
    "Error 409 CONFLICT: new password matches the old one "
    "you have forgotten three times this year."
)


def validate(candidate: str) -> str:
    """Return the candidate only when it obeys the one-line contract."""
    if not isinstance(candidate, str):
        raise TypeError("entry must be text")
    cleaned = candidate.strip()
    if cleaned != candidate:
        raise ValueError("entry must not carry surrounding whitespace")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must occupy exactly one line")
    if not MIN_LENGTH <= len(candidate) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(candidate)} outside "
            f"{MIN_LENGTH} to {MAX_LENGTH} characters"
        )
    return candidate


def write_output(destination: Path, payload: str) -> None:
    """Create the parent directory when needed, then write one line."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(payload + "\n", encoding="utf-8")


def main() -> int:
    message = validate(ENTRY)
    try:
        write_output(OUTPUT_PATH, message)
    except OSError:
        # Local runs may lack a writable /output; the harness provides it.
        fallback = Path("entry.txt")
        write_output(fallback, message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
