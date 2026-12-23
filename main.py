"""Write one sentence: the text message I wish I had sent.

The program assembles the sentence from small parts, checks it against
the gate (UTF-8, 1 to 240 characters, one sentence), prints it, and
writes the identical bytes to entry.txt in the output directory.
"""

import os
import sys


def opening():
    return "hey,"


def sighting():
    return "saw your mom at the grocery store"


def detail():
    return "buying those ginger snaps"


def hiding():
    return "and hid in aisle 4 reading a soup label"


def reason():
    return "so I wouldn't have to tell her"


def twist():
    return "we don't talk anymore"


def parts():
    return [opening(), sighting(), detail(), hiding(), reason(), twist()]


def sentence():
    return " ".join(parts()) + "."


def check(text):
    if not 1 <= len(text) <= 240:
        raise ValueError("entry must be 1 to 240 characters")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be one sentence")
    text.encode("utf-8")
    return text


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text):
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    return path


def main():
    text = check(sentence())
    sys.stdout.write(text)
    write_entry(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
