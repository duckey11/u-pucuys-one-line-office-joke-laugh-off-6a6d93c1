#!/usr/bin/env python3
"""One-line office joke entry.

Writes a single one-line office joke to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output).
No dependencies, no randomness, no clock, no network.
"""

import os

JOKE = (
    "I bought a desk plant so I'd have something alive to talk to "
    "at work, but HR already emailed it the wellness survey."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
