#!/usr/bin/env python3
"""One-Line Office Jokes: write the joke to /output/entry.txt (or argv[1])."""
import os
import sys

JOKE = (
    "My boss said this meeting could have been an email, so I replied-all "
    "to 400 people to agree \u2014 and now there's a meeting about the email."
)


def check(joke: str) -> None:
    assert "\n" not in joke, "joke must be a single line"
    assert 1 <= len(joke) <= 199, f"joke is {len(joke)} chars, need 1-199"


def main() -> None:
    check(JOKE)
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
