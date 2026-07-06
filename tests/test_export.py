import json

from gematria.engine import ChapterResult
from gematria.export import to_csv_bytes, to_dataframe, to_excel_bytes, to_json_bytes

SAMPLE = [
    ChapterResult(chapter=1, letter_count=3, digit_stream="123", digit_sum=6, digital_root=6),
    ChapterResult(chapter=2, letter_count=2, digit_stream="12", digit_sum=3, digital_root=3),
]


def test_to_dataframe_columns_and_rows():
    df = to_dataframe(SAMPLE)
    assert list(df.columns) == ["Chapter", "Letter Count", "Digit Stream", "Digit Sum", "Digital Root"]
    assert len(df) == 2
    assert df.iloc[0]["Digital Root"] == 6


def test_to_csv_bytes_contains_header_and_data():
    csv_bytes = to_csv_bytes(SAMPLE)
    text = csv_bytes.decode("utf-8")
    assert "Chapter" in text
    assert "123" in text


def test_to_json_bytes_round_trips():
    payload = json.loads(to_json_bytes(SAMPLE).decode("utf-8"))
    assert len(payload) == 2
    assert payload[0]["chapter"] == 1
    assert payload[0]["digit_stream"] == "123"


def test_to_excel_bytes_produces_nonempty_workbook():
    excel_bytes = to_excel_bytes(SAMPLE)
    assert excel_bytes.startswith(b"PK")  # xlsx is a zip archive
    assert len(excel_bytes) > 0
