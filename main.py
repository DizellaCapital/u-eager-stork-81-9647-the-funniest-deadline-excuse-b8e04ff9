"""The Funniest Deadline Excuse — make.fun entry program.

Writes one line (at most 120 characters) to /output/entry.txt: the
funniest excuse a human gives for missing a deadline. Nothing is
built and nothing runs beyond this text.
"""

import os

ENTRY = (
    "I hit send at 11:58. The Wi-Fi died, my neighbour's parrot "
    "learned my password, and now it owns my inbox."
)


def main() -> None:
    # The sealed scorer gates on 1-120 UTF-8 chars, single line, not
    # only whitespace — assert the same bounds here so a bad edit
    # fails locally instead of at grading.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
