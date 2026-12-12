"""Restart Required to Update: The Honest One-Line Popup.

Writes the entry's one-line popup to ``entry.txt`` in the output
directory (``MAKEFUN_OUTPUT_DIR``, default ``/output``). The popup
arrives at the worst possible moment: a 3,000-word resignation
letter just finished in Notepad, never saved, and the machine
chooses now to spend 20 minutes updating Bluetooth drivers the
computer does not even have. The contrast is the joke's hinge: an
irreplaceable, life-changing document traded for hardware that
does not exist, punchline on the final words.
"""

import os

LINE = (
    "Restart Required to Install Updates: You just finished typing "
    "a 3,000-word resignation letter in Notepad without "
    "saving—let's take 20 minutes to update Bluetooth drivers "
    "you don't have."
)


def validate(line: str) -> str:
    """Return ``line`` if it passes the entry gate, else raise.

    The gate accepts UTF-8 text of 1 to 199 characters, not only
    whitespace, and the bounty asks for exactly one line, so guard
    both invariants here: a future edit that breaks either one fails
    loudly at build time instead of producing an invalid entry.
    """
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line is {len(line)} characters, gate is 1-199")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line contains a control character or newline")
    return line


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(validate(LINE))


if __name__ == "__main__":
    main()
