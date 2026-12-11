"""Write the one-line late excuse entry for the make.fun bounty.

The entry is a single English line of at most 120 characters. The program
writes it, with no trailing newline, to entry.txt inside the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to OUT_DIR, and
finally to /output.
"""

import os

ENTRY = (
    "I joined the wrong video call at 9:00, presented 6 slides to a baby "
    "shower, and they still want the quarterly forecast."
)


def validate_entry(text):
    """Check the bounty gate: one line, 1 to 120 characters, not blank."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > 120:
        raise ValueError("entry exceeds the 120 character gate")
    text.encode("utf-8")  # raises if the text is not encodable
    return text


def output_dir():
    """Return the directory the entry file belongs in."""
    return (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )


def main():
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(validate_entry(ENTRY))


if __name__ == "__main__":
    main()
