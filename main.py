"""The Printer Finally Answers — make.fun entry.

Writes a single line, the office printer's comeback, to /output/entry.txt.
Deterministic: the same line on every run. Standard library only.
"""

from pathlib import Path

LINE = "Error 0xE3, tray 2: 47,312 sheets fed, zero thank-yous. Today I jam on purpose — good luck explaining that to your 9 a.m. meeting."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
