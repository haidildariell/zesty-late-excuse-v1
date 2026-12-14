"""One-line late excuse entry for make.fun.

Writes the single judged line to /output/entry.txt, falling back to
./output/entry.txt when the absolute output directory is unavailable.
Deterministic: the same line on every run.
"""

import os

SETUP = "Sorry, my Roomba adopted 37 of my socks"
ESCALATION = "would not release my left shoe until I signed a custody schedule."
LINE = SETUP + " and " + ESCALATION


def checked_line():
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    return LINE


def write_entry():
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(checked_line() + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


if __name__ == "__main__":
    print(write_entry())
    print(LINE)
