#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line - make.fun entry.

Writes one text message to /output/entry.txt: the single line a houseplant
sends its owner after a week without water. The line is fixed: a
deterministic program, no input, no randomness, no network.

The line (83 characters, 16 words, three short sentences):

    Day seven, no water. You wrote 'water me' on your hand Monday.
    The ink outlived me.

Why this line: the owner did remember — long enough to write 'water me' on
their own hand on Monday — and then still forgot. The plant's verdict is
deadpan and dark: the ink, a scribble meant to wash off in a day, outlived
the plant it was meant to save. The twist lands on the last two words, the
scene is exactly a text on the owner's phone, and the neglect is felt from
the plant's side: seven days, no water, killed by a reminder that survived
it. No photosynthesis joke, no drama queen, no bare "water me" plea — the
words "water me" appear only as the owner's own forgotten note.

Field check (2 Des 2026 ~21:15 WIB, 281 entries live): the previous draft
angle, "low maintenance", was already taken nearly verbatim by another
entry ("Seven days, no water, and you still introduce me as 'low
maintenance.'", 70 chars) and used by 14 entries in total, so it was
dropped. In the same 281-entry field, no entry uses "ink", "wrote" or
"outlived", and none uses a reminder written on the owner's hand — the
angle is fresh. Saturated angles avoided: "Day seven" + soil dust, plastic
fern watered twice, cactus/succulent condolences, receipts, wills,
divorce/emancipation, "auditioning for autumn", spite, condensation.
"""

import os

LINE = "Day seven, no water. You wrote 'water me' on your hand Monday. The ink outlived me."


def validate_line(text: str) -> None:
    """Gate: UTF-8 text, 1-140 characters, at most 20 words, one line."""
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    assert len(text.split()) <= 20, f"line must be at most 20 words, got {len(text.split())}"
    assert text.strip() == text and text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    validate_line(text)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
