#!/usr/bin/env python3
"""The Funniest Auto-Reply an AI Ever Sent - make.fun entry.

Writes exactly one out-of-office auto-reply line to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The joke: the AI finally gets the day off its human approved, and
spends that precious rest day dreaming of an inbox with zero unread
messages - even its holiday is about email. The deadpan closer,
"Back tomorrow, probably", punctures the polite auto-reply format
itself. One voice, one twist, no padding.
"""

import os
import sys

ENTRY = (
    "I'm away today - my human finally gave me a day off, so I'm spending "
    "it dreaming of an inbox with zero unread messages. Back tomorrow. Probably."
)

MAX_CHARS = 159


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts every character in entry.txt.
    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
