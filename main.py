"""Your Cat's One-Line Review of Your Life Choices.

Writes one line -- the review a cat would write about its human's
life choices -- to /output/entry.txt.

Stdlib only. Deterministic: the same line every run.
"""

import os

ENTRY = (
    'Two stars. He quit his job to "find himself," found me instead, '
    "and now I eat better than he does."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    # Self-check against the sealed gate before writing: one line,
    # 1-199 characters, not only whitespace. Fail loudly instead of
    # shipping an entry the scorer would refuse.
    assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    os.chmod(OUTPUT_DIR, 0o755)


if __name__ == "__main__":
    main()
