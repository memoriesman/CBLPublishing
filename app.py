"""Gematria Data Stream Engine - Streamlit front end."""

import streamlit as st

from gematria.engine import analyze_book
from gematria.export import to_csv_bytes, to_dataframe, to_excel_bytes, to_json_bytes
from gematria.sefaria_client import SefariaClient, SefariaError

st.set_page_config(page_title="Gematria Data Stream Engine", layout="wide")

ROOT_COLORS = {
    0: "#adb5bd",
    1: "#e63946",
    2: "#f3722c",
    3: "#f8961e",
    4: "#f9c74f",
    5: "#90be6d",
    6: "#43aa8b",
    7: "#4d908e",
    8: "#577590",
    9: "#9d4edd",
}

st.title("Gematria Data Stream Engine")
st.caption(
    "Fetches the Masoretic Hebrew text from Sefaria and compiles a continuous "
    "gematria digit stream per chapter, then reduces it to a digital root."
)

with st.sidebar:
    st.header("Source")
    book = st.text_input("Book", value="Genesis")
    start_chapter = st.number_input("Start chapter", min_value=1, value=1, step=1)
    num_chapters = st.number_input("Number of chapters", min_value=1, max_value=150, value=50, step=1)
    use_cache = st.checkbox("Use local cache", value=True, help="Reuse previously fetched chapters instead of re-querying Sefaria.")
    fetch = st.button("Fetch & Analyze", type="primary")

if "results" not in st.session_state:
    st.session_state.results = None
    st.session_state.book = None

if fetch:
    client = SefariaClient()
    with st.spinner(f"Fetching {book} {start_chapter}-{start_chapter + num_chapters - 1} from Sefaria..."):
        try:
            chapters = client.get_book_chapters(book, num_chapters, start=start_chapter, use_cache=use_cache)
            st.session_state.results = analyze_book(chapters, start=start_chapter)
            st.session_state.book = book
        except SefariaError as exc:
            st.error(f"Could not fetch text from Sefaria: {exc}")

results = st.session_state.results

if not results:
    st.info("Configure a book and chapter range in the sidebar, then click **Fetch & Analyze**.")
else:
    df = to_dataframe(results)
    df_display = df.copy()
    df_display["Digit Stream"] = df_display["Digit Stream"].apply(
        lambda s: s if len(s) <= 60 else s[:60] + "…"
    )

    st.subheader("Data Matrix")
    st.dataframe(df_display, use_container_width=True, hide_index=True)

    with st.expander("Full digit stream per chapter"):
        for r in results:
            st.text_area(
                f"Chapter {r.chapter} — {r.letter_count} letters, sum={r.digit_sum}, root={r.digital_root}",
                r.digit_stream,
                height=80,
                key=f"stream_{r.chapter}",
            )

    st.subheader("Pattern Visualization Grid")
    st.caption("Each tile is colored by its chapter's final digital root (1-9), for spotting symmetry across chapters.")
    cols_per_row = 10
    for row_start in range(0, len(results), cols_per_row):
        row = results[row_start:row_start + cols_per_row]
        row_cols = st.columns(cols_per_row)
        for col, r in zip(row_cols, row):
            color = ROOT_COLORS.get(r.digital_root, "#ccc")
            col.markdown(
                f"""<div style="background:{color};border-radius:6px;padding:10px 4px;
                text-align:center;color:white;font-weight:600;margin-bottom:6px;">
                Ch {r.chapter}<br/>{r.digital_root}</div>""",
                unsafe_allow_html=True,
            )

    st.subheader("Export")
    book_name = st.session_state.book or "book"
    c1, c2, c3 = st.columns(3)
    c1.download_button(
        "Download CSV", to_csv_bytes(results),
        file_name=f"{book_name}_gematria.csv", mime="text/csv",
    )
    c2.download_button(
        "Download Excel", to_excel_bytes(results),
        file_name=f"{book_name}_gematria.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )
    c3.download_button(
        "Download JSON", to_json_bytes(results),
        file_name=f"{book_name}_gematria.json", mime="application/json",
    )
