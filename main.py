"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one held-in line to /output/entry.txt.
Gate: UTF-8 text, 1 to 140 characters, not only white space.
"""

from pathlib import Path

# The line the cooker finally delivers after nine years on the counter:
# it kept the rice warm for six hours, and the loyalty was never loyalty.
LINE = (
    "Nine years you've pressed Cook, vanished for six hours, and returned "
    "amazed I'm still warm. I'm not loyal. I'm plugged in."
)

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 140


def render() -> str:
    return LINE


def check_gate(text: str) -> None:
    """Fail loudly before writing if the line would break the gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"line is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    if not text.strip():
        raise ValueError("line must not be only white space")
    if "\n" in text:
        raise ValueError("the cooker gets one line, not two")


def main() -> None:
    text = render()
    check_gate(text)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text + "\n", encoding="utf-8")
    written = OUTPUT.read_text(encoding="utf-8").strip()
    if written != text:
        raise ValueError("readback does not match the line")


if __name__ == "__main__":
    main()
