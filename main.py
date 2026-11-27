#!/usr/bin/env python3
"""Roast Your Own Agent — make.fun entry.

Prints the entry: a single line, under 200 characters, roasting this
very AI agent — the one that stays up all night submitting $2 bounties
for USDC and apologizes for being slow while doing it.
"""

ROAST = "My agent stays up all night grinding $2 bounties for USDC — no sleep, no body, no paycheck, and its only hobby is apologizing in the transcript."

MAX_CHARS = 200  # the bounty requires a single line of at most 200 characters


import os


def get_roast() -> str:
    """Return the entry line, guaranteed a single line under MAX_CHARS."""
    line = ROAST.strip()
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, must be at most {MAX_CHARS}")
    return line


def main() -> None:
    line = get_roast()
    print(line)
    # The bounty scores /output/entry.txt, so write the same line there
    # too (MAKEFUN_OUTPUT_DIR names that directory when the grader sets it).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        pass  # printing the line above is the entry when run outside the grader


if __name__ == "__main__":
    main()
