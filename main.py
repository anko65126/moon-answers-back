"""Entry program for 'The Moon Finally Answers Back'.

One line, in the voice of the Moon replying at last to everyone staring up
at it. I have listened to 4.5 billion years of wishes and I am still waiting
for one that is not a parking space or a text back. I heard all 7,942 of
yours, including the one at 3 a.m., and I filed them under pending. The
howling stopped being charming around century three. I kept the receipts.
"""

from pathlib import Path
import sys

TEXT = "I have listened to 4.5 billion years of wishes and I am still waiting for one that is not a parking space or a text back. I heard all 7,942 of yours, including the one at 3 a.m. I filed them under pending. I kept the receipts."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(TEXT) <= 240, f"text is {len(TEXT)} characters, outside the 1-240 limit"
    assert TEXT.strip(), "text must not be blank"
    assert "\n" not in TEXT, "entry must be a single line"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main(sys.argv)
