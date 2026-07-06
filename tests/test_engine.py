import pytest

from gematria.engine import (
    ChapterResult,
    analyze_book,
    analyze_chapter,
    chapter_to_digit_stream,
    digit_sum,
    digital_root,
    verse_to_digit_stream,
)


def test_verse_to_digit_stream_simple():
    # א=1, ב=2, ג=3
    assert verse_to_digit_stream("אבג") == "123"


def test_verse_to_digit_stream_multi_digit_values():
    # ת=400, ק=100, י=10
    assert verse_to_digit_stream("תקי") == "40010010"


def test_verse_to_digit_stream_ignores_niqqud_and_spaces():
    assert verse_to_digit_stream("בְּרֵאשִׁית") == verse_to_digit_stream("בראשית")


def test_chapter_to_digit_stream_concatenates_verses_in_order():
    stream, count = chapter_to_digit_stream(["אב", "גד"])
    assert stream == "12" + "34"
    assert count == 4


def test_chapter_to_digit_stream_counts_letters_not_digits():
    # תקי -> letters=3, but digit stream "40010010" has 8 characters.
    stream, count = chapter_to_digit_stream(["תקי"])
    assert count == 3
    assert stream == "40010010"


def test_digit_sum_basic():
    assert digit_sum("123") == 6
    assert digit_sum("40010010") == 4 + 0 + 0 + 1 + 0 + 0 + 1 + 0


def test_digit_sum_empty_stream_is_zero():
    assert digit_sum("") == 0


@pytest.mark.parametrize(
    "n,expected",
    [
        (0, 0),
        (5, 5),
        (9, 9),
        (10, 1),
        (18, 9),  # 18 -> 9
        (99, 9),  # 99 -> 18 -> 9
        (123, 6),  # 123 -> 6
        (999999999, 9),  # 9*9=81 -> 9
    ],
)
def test_digital_root(n, expected):
    assert digital_root(n) == expected


def test_digital_root_negative_raises():
    with pytest.raises(ValueError):
        digital_root(-1)


def test_analyze_chapter_produces_expected_result():
    result = analyze_chapter(1, ["אבג"])  # 1+2+3 = 6, digit_sum of "123" = 6
    assert isinstance(result, ChapterResult)
    assert result.chapter == 1
    assert result.letter_count == 3
    assert result.digit_stream == "123"
    assert result.digit_sum == 6
    assert result.digital_root == 6


def test_analyze_book_numbers_chapters_from_start():
    chapters = [["אב"], ["גד"], ["הו"]]
    results = analyze_book(chapters, start=5)
    assert [r.chapter for r in results] == [5, 6, 7]


def test_chapter_result_preview_truncates_long_streams():
    result = ChapterResult(chapter=1, letter_count=100, digit_stream="1" * 100, digit_sum=100, digital_root=1)
    preview = result.preview(length=10)
    assert preview == "1" * 10 + "…"


def test_chapter_result_preview_no_truncation_needed():
    result = ChapterResult(chapter=1, letter_count=3, digit_stream="123", digit_sum=6, digital_root=6)
    assert result.preview(length=10) == "123"
