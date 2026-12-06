"""Contest entry for "Quantum One-Liner Sprint".

The brief asks for one line, at most 280 characters, in the voice of a
quantum computer itself. My angle: the machine did the job in every
parallel universe at once, and the only universe where the code actually
ran is also the one where it refuses to give a straight answer.
The joke lands on the gap between infinite compute and zero certainty:
it can do everything, everywhere, and still answer with a shrug.
This program writes that one line to /output/entry.txt (UTF-8,
newline-terminated) so the harness can grade it as plain text.
"""

import os

# The entry itself: one sentence, spoken by the quantum computer.
ENTRY = "I ran your code in every universe at once; in most of them it crashed on the spot, and in the one where it worked it just said 'probably' and asked me to stop watching."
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
