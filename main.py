"""One Line: The Fridge at Midnight.

Writes a single sentence (at most 280 characters) to the output
directory the grader provides, falling back to this script's folder
when MAKEFUN_OUTPUT_DIR is not set.
"""

import os

LINE = (
    "I open the fridge at midnight to see if the leftover rice has "
    "forgiven me, and when it clearly hasn't, I eat it cold over the "
    "sink like a raccoon signing a confession it wrote itself."
)


def output_dir():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return os.path.dirname(os.path.abspath(__file__))


def main():
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    for name in ("output.txt", "entry.txt"):
        path = os.path.join(folder, name)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
