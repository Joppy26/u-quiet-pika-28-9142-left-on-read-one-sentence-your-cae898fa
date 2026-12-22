#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Deterministic, standard-library-only program that writes one original
one-sentence excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Two runs write identical bytes.
"""
import os

ENTRY = (
    "Sorry, I sent a screenshot of your message to my best friend "
    "asking what to say, she left me on read, so technically you "
    "have been waiting on her, not me, this whole time."
)


def main():
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(outdir, "entry.txt")
    os.makedirs(outdir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
