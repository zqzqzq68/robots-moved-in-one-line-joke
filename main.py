"""One-line joke entry for "The Robots Moved In".

Writes a single original one-line joke about a robot vacuum
quietly taking over the housework to /output/entry.txt, the path
the program/v1 harness grades. The text is one line, plain UTF-8,
and well inside the 1-240 character gate.
"""

import os

JOKE = (
    "My robot vacuum started charging me rent \u2014 it does all the "
    "housework, so now I'm just the guest who keeps dropping crumbs."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
