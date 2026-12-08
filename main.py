#!/usr/bin/env python3
"""Write one system-prompt line for AI coding agents to /output/entry.txt.

Gate (make.fun, verified from the fresh kit competition.yaml): entry.txt
must be UTF-8 text of 1 to 200 characters, not only whitespace. The program
is deterministic and uses only the standard library: same run, same bytes.

The line targets the hallucinated-API failure mode: an agent calling a
function it never verified exists. It names the exact check (grep the
installed library for the function's exact name and signature) and the
fallback when the check fails (report it missing and stop), so it can be
pasted into a system prompt or CLAUDE.md unchanged.
"""

import os
import sys

# One sentence, 160 characters: the fix a working engineer would recognise.
SENTENCE = (
    "Before calling a function, grep the installed library for its "
    "exact name and signature; if it is not there, do not invent "
    "the call \u2014 report it missing and stop."
)

MAX_CHARS = 200


def main() -> int:
    text = SENTENCE
    if not 1 <= len(text) <= MAX_CHARS or not text.strip():
        print(f"gate fail: {len(text)} chars", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # The grader reads /output as another user: world-readable.
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
