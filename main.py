#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late - entry program.

Writes one single-line excuse to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).

Candidates weighed against the published judge brief, in its
order: (1) a one-line excuse for being late, (2) funnier,
(3) more human, (4) more original, and (5) drier, more
specific and more surprising rather than a generic template
like "traffic was bad". Length for its own sake does not
count, so nothing is padded to fill the 120 characters.

1. A locked-door line: leaving early, then going back after
   locking up with great commitment and no keys. Specific,
   but locked-out is a crowded template in a field this size.
2. A glasses line: searching ten minutes for glasses already
   being worn, then needing a minute to recover. Human, yet
   the setup is a stock joke the judge will have seen often.
3. A furniture line: one shoe on, sitting down for the other
   and briefly becoming furniture. Dry and visual, though it
   reads more like a confession than an excuse with a cause.
4. A dignity line: leaving on time, then returning for the
   dignity left in the shower. Neat turn, but abstract -
   nothing actually happens in it.
5. Chosen: the mistaken wave. Waving back at a stranger who
   was waving at his wife behind the narrator is a small,
   instantly recognisable social disaster; the excuse then
   escalates dryly - rather than admit it, the narrator has
   to pretend to live the other way, and that detour is why
   they are late. The cause, the embarrassment and the
   consequence all land in one breath, and the punch word
   ("way") comes last with nothing cuttable before it.
"""

import os
import sys

LINE = (
    "Sorry, I waved back at a stranger waving at his wife "
    "behind me, then had to pretend I lived the other way."
)


def validate(text):
    """Return a list of gate failures for text ([] means pass)."""
    problems = []
    if not text.strip():
        problems.append("blank or whitespace only")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if not 1 <= len(text) <= 120:
        problems.append("length %d outside 1-120" % len(text))
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if "  " in text:
        problems.append("double space")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("control character")
    if any(ch in "\u00a0\u200b\u200c\u200d\u2060\ufeff" for ch in text):
        problems.append("invisible or non-breaking character")
    try:
        text.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        problems.append("not encodable as UTF-8")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        print("gate failure: %s" % "; ".join(problems), file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(LINE.encode("utf-8"))
    with open(path, "rb") as handle:
        raw = handle.read()
    if raw != LINE.encode("utf-8"):
        print("written bytes differ from chosen line", file=sys.stderr)
        return 1
    written = raw.decode("utf-8", errors="strict")
    problems = validate(written)
    if problems:
        print("gate failure on disk: %s" % "; ".join(problems),
              file=sys.stderr)
        return 1
    print("Wrote entry.txt: %d characters (%d bytes)"
          % (len(written), len(raw)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
