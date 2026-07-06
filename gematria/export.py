"""Export gematria analysis results to CSV, Excel, or JSON."""

import json
from io import BytesIO
from typing import Sequence

import pandas as pd

from .engine import ChapterResult


def to_dataframe(results: Sequence[ChapterResult]) -> pd.DataFrame:
    return pd.DataFrame(
        [
            {
                "Chapter": r.chapter,
                "Letter Count": r.letter_count,
                "Digit Stream": r.digit_stream,
                "Digit Sum": r.digit_sum,
                "Digital Root": r.digital_root,
            }
            for r in results
        ]
    )


def to_csv_bytes(results: Sequence[ChapterResult]) -> bytes:
    return to_dataframe(results).to_csv(index=False).encode("utf-8")


def to_json_bytes(results: Sequence[ChapterResult]) -> bytes:
    payload = [
        {
            "chapter": r.chapter,
            "letter_count": r.letter_count,
            "digit_stream": r.digit_stream,
            "digit_sum": r.digit_sum,
            "digital_root": r.digital_root,
        }
        for r in results
    ]
    return json.dumps(payload, ensure_ascii=False, indent=2).encode("utf-8")


def to_excel_bytes(results: Sequence[ChapterResult]) -> bytes:
    buffer = BytesIO()
    to_dataframe(results).to_excel(buffer, index=False, sheet_name="Gematria")
    return buffer.getvalue()
