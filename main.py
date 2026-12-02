"""The Microwave's Best Excuse — entry writer.

Writes the microwave's one-sentence excuse to the output path
(ENTRY_OUT env, default /output/entry.txt). No trailing newline.
"""

import os

ENTRY = (
    "The magnetron quit mid-shift, so I just kept spinning the plate "
    "and hoped you wouldn't notice."
)


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Re-read and verify the written bytes match the entry exactly.
    with open(out, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from ENTRY"
    assert 1 <= len(ENTRY) <= 280, "outside the 1-280 char gate"
    assert "\n" not in ENTRY, "entry must be a single line"


if __name__ == "__main__":
    main()
