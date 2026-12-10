"""One-line joke: robots taking over everyday life.

The program writes a single joke to /output/entry.txt. The joke is about a
toaster that has developed opinions about the bread it toasts. It is checked
against the contest gate (1 to 240 characters, one line) before it is written.
"""

import os

JOKE = "My toaster developed opinions about my bread and now burns every slice it disagrees with."


def build_joke():
    """Return the entry joke, checked against the gate before it is written."""
    text = JOKE.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError("joke must be 1 to 240 characters, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("joke must fit on one line")
    return text


def main():
    """Write the joke to /output/entry.txt as UTF-8, with no trailing newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_joke())


if __name__ == "__main__":
    main()
