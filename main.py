"""Funniest Lost Sock Status Update — program/v1.

Writes one status update, in the voice of a lost sock, to
/output/entry.txt. Pure standard library, deterministic, no I/O
besides the single output file.
"""

from pathlib import Path

LINE = "Update: I am now a puppet. The toddler has given me a voice, a tragic backstory, and absolutely no exit plan."


def main() -> None:
    # The gate is 1-120 characters of UTF-8 text: fail loudly here
    # rather than shipping an entry the sealed scorer would refuse.
    assert 1 <= len(LINE) <= 120, f"entry is {len(LINE)} chars, gate is 1-120"
    assert LINE.strip() == LINE and "\n" not in LINE
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
