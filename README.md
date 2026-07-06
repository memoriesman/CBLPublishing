# CBLPublishing — Gematria Data Stream Engine

A tool for gematria research on the Hebrew Bible: it pulls the Masoretic
text from the [Sefaria](https://www.sefaria.org) API, converts each chapter
into one continuous gematria digit stream, and reduces that stream to a
digit sum and a single-digit "digital root" for pattern analysis.

## How it works

1. **Sourcing** (`gematria/sefaria_client.py`) — fetches each chapter
   (`GET https://www.sefaria.org/api/texts/{book}.{chapter}`) and pulls the
   Hebrew (`he`) verse array. Responses are cached to `.cache/sefaria/` so
   repeated analyses don't re-hit the network.
2. **Mapping** (`gematria/mapping.py`) — standard (Mispar Hechrachi) letter
   values, including sofit/final forms, which carry the same value as their
   base letter (ך=20, ם=40, ן=50, ף=80, ץ=90).
3. **Cleansing** (`gematria/cleaner.py`) — strips HTML annotations, spaces,
   punctuation, digits, niqqud (vowel points), and cantillation marks,
   leaving only the bare consonantal letters.
4. **Compiling engine** (`gematria/engine.py`):
   - Converts every letter in a chapter into its numeric value and
     concatenates all of them into one digit string.
   - **Digit sum**: sums every individual digit character in that string.
   - **Digital root**: repeatedly sums the digits of that result until a
     single digit (1-9) remains.
5. **Export** (`gematria/export.py`) — CSV, Excel (.xlsx), and JSON output
   of the per-chapter results.
6. **UI** (`app.py`, Streamlit) — a data matrix table (chapter, letter
   count, truncated/expandable digit stream, digit sum, digital root), a
   colored pattern-visualization grid keyed by digital root, and export
   buttons.

## Setup

```bash
pip install -r requirements.txt
```

## Run the app

```bash
streamlit run app.py
```

Enter a book name (e.g. `Genesis`) and chapter range in the sidebar, then
click **Fetch & Analyze**.

## Run the tests

```bash
pytest
```

All core logic (mapping, cleansing, digit-stream/digit-sum/digital-root
math, export, and the Sefaria client) is covered with unit tests; the
Sefaria client tests use a fake HTTP session so they don't require network
access.

## Note on network access

This engine calls `https://www.sefaria.org/api/texts/...` directly.
In some sandboxed/CI environments outbound access to `sefaria.org` may be
blocked by network policy — if `Fetch & Analyze` errors out, check that the
environment allows outbound HTTPS to `www.sefaria.org`. The application
code itself does not depend on this repo's execution environment; it works
in any environment with normal internet access.
