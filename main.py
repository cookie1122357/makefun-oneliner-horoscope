"""Funniest One-Line Programmer Horoscope: Mercury retrograde meets production."""

import os

ENTRY = "Mercury is in retrograde, your code is in production, and the stars say: do not deploy on Friday, for the universe has already merged your mistakes."
LIMIT = 159

def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    run()

# The judge reads /output/entry.txt; nothing else leaves this repo.
