#!/usr/bin/env python3
"""Write one system-prompt sentence for AI coding agents to /output/entry.txt.

The sentence targets the broken verification loop: an agent claiming a fix
works without ever running the failing test. It names the exact proof the
agent must produce — the failing test's own output, pasted into its reply.
"""

import os
import stat

SENTENCE_PARTS = (
    "Never claim a fix works until you have run the failing test yourself "
    "and pasted its output",
    "a green suite you never ran is a hallucination.",
)

# One sentence: a rule clause, then the reason clause, joined on an em dash.
SENTENCE = " \u2014 ".join(SENTENCE_PARTS)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    os.chmod(OUTPUT_PATH, 0o644)
    # Confirm the file the grader will read: readable by uid 65534.
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    assert mode == 0o644, f"unexpected mode {oct(mode)} on {OUTPUT_PATH}"


if __name__ == "__main__":
    main()
