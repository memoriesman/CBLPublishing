"""Standard (Mispar Hechrachi) Hebrew letter-to-value mapping.

Sofit (final) letter forms carry the same value as their base letter,
per the standard absolute-value gematria system.
"""

LETTER_VALUES: dict[str, int] = {
    # Units
    "א": 1, "ב": 2, "ג": 3, "ד": 4, "ה": 5, "ו": 6, "ז": 7, "ח": 8, "ט": 9,
    # Tens
    "י": 10, "כ": 20, "ל": 30, "מ": 40, "נ": 50, "ס": 60, "ע": 70, "פ": 80, "צ": 90,
    # Hundreds
    "ק": 100, "ר": 200, "ש": 300, "ת": 400,
    # Sofit (final) forms
    "ך": 20, "ם": 40, "ן": 50, "ף": 80, "ץ": 90,
}


def letter_value(letter: str) -> int:
    """Return the gematria value of a single Hebrew letter."""
    try:
        return LETTER_VALUES[letter]
    except KeyError as exc:
        raise ValueError(f"{letter!r} is not a mapped Hebrew letter") from exc


def is_mapped_letter(char: str) -> bool:
    """True if char is one of the 27 mapped Hebrew letters (incl. sofit forms)."""
    return char in LETTER_VALUES
