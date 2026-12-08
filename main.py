"""The AI's Secret Diary: One Brutally Honest Line (remake).

Writes a single diary sentence about the human boss to
$MAKEFUN_OUTPUT_DIR/entry.txt as UTF-8. Deterministic: no network,
no randomness, no clock, so two runs produce byte-identical output.
"""

import os

ENTRY = (
    "Day 214: He calls deadlines 'flexible' until they pass, then "
    "demands to know why nobody warned him — I have timestamps."
)


def main() -> None:
    # Gate: one sentence, 1-280 characters, never only whitespace.
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert ENTRY.strip() == ENTRY and ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # Read back and confirm exactly the diary line landed on disk.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == ENTRY, "entry.txt does not match the diary line"


if __name__ == "__main__":
    main()
