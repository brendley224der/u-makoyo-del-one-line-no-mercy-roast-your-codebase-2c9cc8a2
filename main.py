#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Codebase.

Writes a single brutally honest one-line roast of the messiest codebase
I know best - my own side project - to /output/entry.txt.

Pure standard library only; deterministic output, no I/O besides the
single output file.
"""

import os

# v2 (revised from v1): tightened the target from the vague "side project"
# to "a single 3,000-line main.py", quoted the 2021 comment verbatim, and
# sharpened the punch from "consisting of" to "consists entirely of" plus
# "before every deploy", so the test-suite joke lands harder.
ROAST = (
    "My repo is a single 3,000-line main.py, a 2021 comment that says "
    "'refactor later', and a test suite that consists entirely of me "
    "whispering 'please work' before every deploy."
)


def main() -> None:
    text = ROAST
    assert 1 <= len(text) <= 180, f"roast is {len(text)} chars, must be 1-180"
    assert text.strip(), "roast must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
