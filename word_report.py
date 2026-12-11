"""Create a simple word report from a UTF-8 text file."""

import sys
from collections import Counter
from pathlib import Path

PUNCTUATION = ".,!?;:\"()"
DEFAULT_FILE = Path(__file__).with_name("notes.txt")


def read_text(path):
    """Read and return all text from path, or report a missing file."""
    try:
        with Path(path).open("r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: file not found: {path}", file=sys.stderr)
        return None


def clean_words(text):
    """Return lowercase whitespace-separated words without edge punctuation."""
    cleaned = []
    for piece in text.split():
        word = piece.lower().strip(PUNCTUATION)
        if word:
            cleaned.append(word)
    return cleaned


def top_words(words, how_many=5):
    """Return the most common words and counts, most common first."""
    return Counter(words).most_common(how_many)


def main():
    """Read a file and print its line, word, and frequency report."""
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_FILE
    text = read_text(path)
    if text is None:
        return 1

    pieces = text.split()
    words = clean_words(text)
    print(f"Word report for {path.name}")
    print(f"Line count: {len(text.splitlines())}")
    print(f"Word count: {len(pieces)}")
    print("Five most common cleaned words:")
    for word, count in top_words(words):
        print(f"  {word}: {count}")
    if not words:
        print("  (no words to count)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
