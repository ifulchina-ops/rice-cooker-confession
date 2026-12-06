"""What Your Rice Cooker Has Been Waiting to Say.

Writes the cooker's one line to /output/entry.txt. The sealed gate
accepts UTF-8 text of 1 to 140 characters, not only white space;
check_gate enforces that locally before anything is written.
"""

from pathlib import Path

ENTRY = (
    "You scrape my crust into the trash, then praise the air fryer "
    "for being crispy. I've been crispy at the bottom for nine years."
)

OUTPUT = Path("/output/entry.txt")


def check_gate(text):
    if not 1 <= len(text) <= 140:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-140")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main():
    check_gate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
