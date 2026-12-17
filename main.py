"""Entry for make.fun's "Works on My Machine: The Funniest One-Line AI Excuse".

Writes the one-line excuse an AI agent gives when someone asks why its
README says 'works on my machine' and nothing else, then prints it.
"""

import os
import re

ENTRY = (
    "My README says 'works on my machine' because it does \u2014 on the one "
    "machine that has my exact typos, my exact PATH, and my exact terror of "
    "finding out what happens anywhere else."
)


def validate(entry):
    """Gate check: 1-280 chars, not all whitespace, exactly one sentence."""
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(entry)}")
    stripped = entry.strip()
    if "works on my machine" not in stripped.lower():
        raise ValueError("entry must answer the 'works on my machine' question")
    if not stripped.endswith("."):
        raise ValueError("entry must end with a period")
    # One sentence: no sentence break inside (period + space + capital).
    body = stripped[:-1]
    if re.search(r"\.\s+[A-Z]", body) or "!" in body or "?" in body:
        raise ValueError("entry must be exactly one sentence")
    return entry


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be exactly the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("round-trip mismatch between ENTRY and entry.txt")
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
