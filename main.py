"""Restart Required to Update: The Honest One-Line Popup.

Writes exactly one brutally honest restart popup line (164 characters)
to <output>/entry.txt.

Deterministic: no network, no randomness, no wall clock. The output
directory honours MAKEFUN_OUTPUT_DIR (as the grader sets it) and
defaults to /output.
"""

import os

ENTRY = (
    "Restart required: 3,214 lines of uncommitted code, written since "
    "midnight, will be discarded in 45 seconds, and git will remember "
    "only that you never typed git add."
)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(text, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    # Gate bounty: entry.txt harus 1-199 karakter.
    assert 1 <= len(ENTRY) <= 199, f"panjang entry {len(ENTRY)} di luar gate"
    assert "\n" not in ENTRY, "entry harus satu baris"
    write_entry(ENTRY, os.path.join(output_dir(), "entry.txt"))


if __name__ == "__main__":
    main()
