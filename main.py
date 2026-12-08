#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.

The whole entry is a single sentence: a growth idea for AgentQuest
(more badge mints, more daily check-ins). This program writes that
sentence, and nothing else, to ``entry.txt`` in the output directory
the harness provides (``MAKEFUN_OUTPUT_DIR``, default ``/output``).

The competition gate accepts UTF-8 text of 1 to 240 characters that
is not only whitespace, so the program checks its own sentence
against that gate before writing it.
"""

import os
import sys

# The entry sentence, kept in two halves so each half can be read on
# its own: the mechanic (shards, a seven-day streak, melting) and the
# behaviour it causes (coming back daily to protect the badge).
MECHANIC = (
    "Each daily check-in mints one shard of a badge that is only "
    "completed by an unbroken seven-day streak, and missing a day "
    "melts the shards"
)
PAYOFF = "so users come back every day to protect a badge they have almost earned."
SENTENCE = MECHANIC + " \u2014 " + PAYOFF

# The published gate: UTF-8 text of 1 to 240 characters, not only
# whitespace. The sentence above is 212 characters.
MIN_CHARS = 1
MAX_CHARS = 240


def output_path() -> str:
    """Where the harness wants the entry text: <output dir>/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = SENTENCE
    # Self-check against the published gate before writing anything.
    if not text.strip() or not MIN_CHARS <= len(text) <= MAX_CHARS:
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    # Write the sentence exactly: no trailing newline, no extra output.
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
