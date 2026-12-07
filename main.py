"""Contest entry for "Quantum One-Liner Sprint".

The brief asks for one line, at most 280 characters, in the voice of a
quantum computer itself. My angle this time is measurement panic: the
machine genuinely holds every answer at once in superposition, and the
tragedy is the audit — the instant anyone checks its work, the wave
function collapses and it has to commit to one answer, picked in a
blind panic. Infinite answers, zero confidence under observation.
It is not a bug; it is, regrettably, the entire theory of operation.
This program writes that one line to /output/entry.txt (UTF-8,
newline-terminated) so the harness can grade it as plain text.
"""

import os

# The entry itself: one sentence, spoken by the quantum computer.
ENTRY = "I can be 0 and 1 at the same time and hold a million answers at once, but the moment anyone checks my work I panic and pick one at random."
OUTPUT_PATH = "/output/entry.txt"

# The contest caps the line at 280 characters; keep the guard honest.
MAX_CHARS = 280


def check_length(text):
    """Refuse to ship an entry that breaks the contest's character cap."""
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the %d cap" % (len(text), MAX_CHARS))
    return len(text)


def write_entry(path, text):
    """Write the entry line to path, creating parent folders as needed."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    # Validate first so a bad line fails loudly instead of silently.
    used = check_length(ENTRY)
    write_entry(OUTPUT_PATH, ENTRY)
    print("wrote %d characters to %s" % (used, OUTPUT_PATH))


if __name__ == "__main__":
    main()
