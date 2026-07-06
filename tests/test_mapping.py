import pytest

from gematria.mapping import LETTER_VALUES, is_mapped_letter, letter_value


def test_unit_values():
    assert letter_value("א") == 1
    assert letter_value("ט") == 9


def test_tens_values():
    assert letter_value("י") == 10
    assert letter_value("צ") == 90


def test_hundreds_values():
    assert letter_value("ק") == 100
    assert letter_value("ת") == 400


def test_sofit_forms_match_base_letter_value():
    assert letter_value("ך") == letter_value("כ") == 20
    assert letter_value("ם") == letter_value("מ") == 40
    assert letter_value("ן") == letter_value("נ") == 50
    assert letter_value("ף") == letter_value("פ") == 80
    assert letter_value("ץ") == letter_value("צ") == 90


def test_all_22_letters_plus_5_sofit_forms_mapped():
    assert len(LETTER_VALUES) == 27


def test_is_mapped_letter():
    assert is_mapped_letter("א") is True
    assert is_mapped_letter("a") is False
    assert is_mapped_letter(" ") is False


def test_unmapped_letter_raises():
    with pytest.raises(ValueError):
        letter_value("a")
