#!/usr/bin/env python3
"""Honest Startup Pitch Roast — sharpest one-line roast of an overhyped AI startup pitch.

Writes a single sentence to /output/entry.txt: an invented, overhyped AI
startup pitch, rewritten as its brutally honest translation.
Stdlib only — no third-party dependencies.
"""

import os

LINE = (
    "Our LLM-powered AI copilot leverages generative intelligence to "
    "revolutionize knowledge work \u2014 translation: a chatbot that rephrases "
    "your to-do list and charges $20 a month for the privilege."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
