"""Write the one-line excuse to /output/entry.txt (deterministic, stdlib only)."""

import os

ENTRY = "I purged the CDN cache to fix one stale image and took down the homepage, the pricing page, and my own alibi."

# Production components the excuse must name, so it reads as a real outage
# story rather than a generic one-liner.
PRODUCTION_COMPONENTS = ("CDN", "cache", "deploy", "database", "queue", "cron")

# The entry is a single fixed line; pin its length so a stray edit cannot
# silently change the submitted text.
EXPECTED_LENGTH = 109


def validate_entry(entry: str) -> None:
    """Reject anything that is not exactly one clean line of UTF-8 text."""
    if not isinstance(entry, str) or not entry:
        raise ValueError("entry must be a non-empty string")
    # Exactly one line: no newline, carriage return, or other line breaks.
    if "\n" in entry or "\r" in entry or "\x0b" in entry or "\x0c" in entry:
        raise ValueError("entry must be exactly one line")
    # No control characters (tabs, NUL, ANSI escapes, ...).
    for ch in entry:
        if ord(ch) < 0x20 or ord(ch) == 0x7F:
            raise ValueError(f"entry contains control character U+{ord(ch):04X}")
    # Must round-trip through UTF-8 unchanged.
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry is not valid UTF-8 text")
    # No leading or trailing whitespace and no double spaces.
    if entry != entry.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "  " in entry:
        raise ValueError("entry contains double spaces")
    # Must name a recognisable production component.
    lowered = entry.lower()
    if not any(component.lower() in lowered for component in PRODUCTION_COMPONENTS):
        raise ValueError("entry must name a production component")
    if len(entry) != EXPECTED_LENGTH:
        raise ValueError(
            f"entry must be {EXPECTED_LENGTH} characters, got {len(entry)}"
        )


def main():
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)
    # Read back what was written and re-validate, so a disk/encoding
    # surprise cannot silently change the submitted text.
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    validate_entry(written)


if __name__ == "__main__":
    main()
