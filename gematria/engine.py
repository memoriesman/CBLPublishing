"""Core gematria data-stream compiling and evaluation engine."""

from dataclasses import dataclass
from typing import List, Sequence, Tuple

from .cleaner import extract_hebrew_letters
from .mapping import letter_value


def verse_to_digit_stream(verse: str) -> str:
    """Convert a single verse into its concatenated gematria digit stream."""
    letters = extract_hebrew_letters(verse)
    return "".join(str(letter_value(ch)) for ch in letters)


def chapter_to_digit_stream(verses: Sequence[str]) -> Tuple[str, int]:
    """Cleanse and convert every verse in a chapter into one continuous
    digit stream. Returns (digit_stream, total_letter_count).
    """
    streams: List[str] = []
    letter_count = 0
    for verse in verses:
        letters = extract_hebrew_letters(verse)
        letter_count += len(letters)
        streams.append("".join(str(letter_value(ch)) for ch in letters))
    return "".join(streams), letter_count


def digit_sum(digit_stream: str) -> int:
    """Sum every individual digit character in the digit stream."""
    return sum(int(d) for d in digit_stream)


def digital_root(n: int) -> int:
    """Reduce n by repeated digit-summing until a single digit remains.

    Returns a value in [0, 9]; 0 only when n is 0.
    """
    if n < 0:
        raise ValueError("digital_root is undefined for negative numbers")
    while n > 9:
        n = sum(int(d) for d in str(n))
    return n


@dataclass
class ChapterResult:
    chapter: int
    letter_count: int
    digit_stream: str
    digit_sum: int
    digital_root: int

    def preview(self, length: int = 60) -> str:
        if len(self.digit_stream) <= length:
            return self.digit_stream
        return f"{self.digit_stream[:length]}…"


def analyze_chapter(chapter_number: int, verses: Sequence[str]) -> ChapterResult:
    stream, letter_count = chapter_to_digit_stream(verses)
    total = digit_sum(stream)
    root = digital_root(total)
    return ChapterResult(
        chapter=chapter_number,
        letter_count=letter_count,
        digit_stream=stream,
        digit_sum=total,
        digital_root=root,
    )


def analyze_book(chapters: Sequence[Sequence[str]], start: int = 1) -> List[ChapterResult]:
    """Run the full pipeline over a sequence of chapters (each a list of verses)."""
    return [analyze_chapter(start + idx, verses) for idx, verses in enumerate(chapters)]
