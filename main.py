#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase — make.fun entry.

Writes one line (at most 180 characters) roasting the entrant's own
codebase to /output/entry.txt.

The roast: the repo still ships its merge conflict markers, because the
only engineer who could resolve them left — so the code chose a side by
itself. A specific, recognizable mess (unresolved conflict markers in
shipped code), a mechanism (the one person who could fix it is gone),
and the darkest, most logical kicker last.
"""
import os

MAX_CHARS = 180  # the competition gate: /output/entry.txt, 1-180 chars

ROAST = ("The repo still ships its merge conflict markers, because the only "
         "engineer who could resolve them left and the code chose a side.")

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    assert "\n" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not waste the budget on padding"
    print(f"wrote {path}: {len(text)} chars")

if __name__ == "__main__":
    main()
