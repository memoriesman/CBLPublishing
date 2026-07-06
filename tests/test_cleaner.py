from gematria.cleaner import extract_hebrew_letters, strip_html


def test_strip_html_removes_tags():
    assert strip_html("<b>שלום</b>") == "שלום"
    assert strip_html('text <sup class="footnote">1</sup> more') == "text 1 more"


def test_extract_hebrew_letters_basic():
    assert extract_hebrew_letters("בְּרֵאשִׁית") == "בראשית"


def test_extract_hebrew_letters_strips_cantillation_and_spaces():
    # Genesis 1:1 with niqqud + cantillation marks, as returned by Sefaria.
    verse = "בְּרֵאשִׁ֖ית בָּרָ֣א אֱלֹהִ֑ים אֵ֥ת הַשָּׁמַ֖יִם וְאֵ֥ת הָאָֽרֶץ׃"
    cleaned = extract_hebrew_letters(verse)
    assert cleaned == "בראשיתבראאלהיםאתהשמיםואתהארץ"
    assert " " not in cleaned
    assert "׃" not in cleaned


def test_extract_hebrew_letters_strips_html_annotations():
    verse = "שָׁלוֹם <i>(peace)</i> עוֹלָם"
    assert extract_hebrew_letters(verse) == "שלוםעולם"


def test_extract_hebrew_letters_preserves_sofit_forms():
    assert extract_hebrew_letters("מֶלֶךְ") == "מלך"


def test_extract_hebrew_letters_ignores_digits_and_punctuation():
    assert extract_hebrew_letters("1. שלום, 2:3!") == "שלום"


def test_extract_hebrew_letters_empty_string():
    assert extract_hebrew_letters("") == ""
