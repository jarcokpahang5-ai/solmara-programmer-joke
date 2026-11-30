#!/usr/bin/env python3
"""Solmara Programmer Joke — make.fun entry.

Writes exactly one line of programmer comedy to /output/entry.txt.
Pure Python standard library, deterministic, no network.
"""

import os

JOKE = "My code worked on the first try, so I spent the rest of the day figuring out what I broke."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = JOKE.strip()
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters,
    # not only whitespace. Count characters, not bytes.
    encoded = text.encode("utf-8")
    if encoded.decode("utf-8") != text:
        raise ValueError("joke is not valid UTF-8 text")
    if not text.strip():
        raise ValueError("joke must not be only whitespace")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"joke must be 1-140 characters, got {len(text)}")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
