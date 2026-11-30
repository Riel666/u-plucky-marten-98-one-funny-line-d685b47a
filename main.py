"""One short funny line that stands on its own — a sign from the universe.

The program writes exactly that line and nothing else to /output/entry.txt.
"""

import os

TEXT = "I asked the universe for a sign. It sent me a parking ticket."


def main():
    assert 1 <= len(TEXT) <= 200, len(TEXT)
    assert TEXT == TEXT.strip()
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
