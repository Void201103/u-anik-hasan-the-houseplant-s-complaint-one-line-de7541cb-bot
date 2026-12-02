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


MAX_CHARS = 140
MAX_WORDS = 20
EXPECTED_SENTENCES = 3


def validate_line(text: str) -> None:
    """Gate: UTF-8 text, 1-140 characters, at most 20 words, one line,
    exactly three sentences, ends with a full stop. Collects every
    violation first so a bad line reports all of them at once."""
    violations = []
    if not 1 <= len(text) <= MAX_CHARS:
        violations.append(f"line must be 1-{MAX_CHARS} chars, got {len(text)}")
    words = text.split()
    if len(words) > MAX_WORDS:
        violations.append(f"line must be at most {MAX_WORDS} words, got {len(words)}")
    if text.strip() != text or not text.strip():
        violations.append("line must not be only whitespace")
    if "\n" in text:
        violations.append("line must be a single line")
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) != EXPECTED_SENTENCES:
        violations.append(
            f"line must have {EXPECTED_SENTENCES} sentences, got {len(sentences)}"
        )
    if not text.endswith("."):
        violations.append("line must end with a full stop")
    if violations:
        raise ValueError("; ".join(violations))


OUTPUT_PATH = "/output/entry.txt"


def build_output(text: str, path: str = OUTPUT_PATH) -> int:
    """Validate the line, then write it verbatim to path. Returns the
    number of characters written; the file holds the line only, no
    trailing newline, so its bytes are exactly the line itself."""
    validate_line(text)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        return f.write(text)


def main() -> None:
    chars = build_output(LINE)
    print(f"wrote {chars} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
