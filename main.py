"""Entry: mom just learned to text, the one-liner.

One line, at most 120 characters, written to entry.txt in
the output directory. All caps, shouting font, and a photo
of her own thumb sent with love and question marks.
"""
import os

# Revised twice: the thumb photo is the detail everyone
# recognises; caps lock throughout (90 chars).
TEXT = (
    "HI DEAR. CALL ME. WHY IS EVERYTHING SHOUTING. I SENT YOU "
    "A PHOTO OF MY THUMB. LOVE, MOM???"
)


def check_line(line):
    # Fumbling thumbs: caps lock, stray punctuation, and an
    # accidental attachment, all in one line.
    assert line == line.upper()
    assert "THUMB" in line
    assert line.endswith("MOM???")
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT) <= 120, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
