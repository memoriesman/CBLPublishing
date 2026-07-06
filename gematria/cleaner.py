"""Text cleansing utilities.

Strips HTML annotations, spaces, punctuation, digits, niqqud (vowel points),
and cantillation marks, leaving only the bare Hebrew consonantal letters
(including sofit/final forms).
"""

import re

_HTML_TAG_RE = re.compile(r"<[^>]+>")
_HEBREW_LETTER_RE = re.compile(r"[א-ת]")


def strip_html(text: str) -> str:
    """Remove HTML tags (e.g. footnote/annotation markup) from text."""
    return _HTML_TAG_RE.sub("", text)


def extract_hebrew_letters(text: str) -> str:
    """Return only the core Hebrew consonantal letters found in text.

    Niqqud, cantillation marks, spaces, punctuation and non-Hebrew
    characters fall outside the \\u05D0-\\u05EA block and are dropped
    automatically.
    """
    return "".join(_HEBREW_LETTER_RE.findall(strip_html(text)))
