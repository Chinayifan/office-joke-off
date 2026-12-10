"""The One-Sentence Office Joke-Off: one original office-life joke.

Writes the entry -- one original one-sentence office joke, under 200
characters -- to /output/entry.txt.
"""

import os

JOKE = (
    "HR said the office plants boost morale, so now the ficus gets a "
    "performance review and I have a one-on-one scheduled with a fern."
)

# The gate requires exactly one sentence: a single terminal punctuation
# mark, with no other sentence-ending mark inside the line.
TERMINATORS = (".", "!", "?")


def build_entry() -> str:
    """The joke, as a single sentence.

    The gate allows 1 to 199 characters of UTF-8 text, not only
    whitespace, so check the line before writing it.
    """
    if not 1 <= len(JOKE) <= 199:
        raise ValueError("joke must be 1 to 199 characters")
    if "\n" in JOKE or JOKE != JOKE.strip():
        raise ValueError("joke must be a single line with no surrounding whitespace")
    if sum(JOKE.count(t) for t in TERMINATORS) != 1:
        raise ValueError("joke must be exactly one sentence")
    if not JOKE.endswith(TERMINATORS):
        raise ValueError("joke must end with sentence punctuation")
    return JOKE + "\n"


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
