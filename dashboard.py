"""Explore a small CSV with Streamlit. Run with streamlit run dashboard.py."""
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

SAMPLE = Path(__file__).with_name("sample.csv")
MAX_BYTES = 5_000_000


def read_table(source):
    """Read a UTF-8 CSV and reject empty inputs with a useful message."""
    try:
        frame = pd.read_csv(source, encoding="utf-8-sig")
    except (UnicodeDecodeError, pd.errors.ParserError, pd.errors.EmptyDataError) as exc:
        raise ValueError("Choose a UTF-8 CSV with a header and consistent columns.") from exc
    if frame.empty:
        raise ValueError("Add at least one data row below the header.")
    return frame


def visualize(frame):
    numbers = frame.select_dtypes(include="number").dropna(axis=1, how="all").columns.tolist()
    groups = [name for name in frame.select_dtypes(exclude="number")
              if 0 < frame[name].nunique() <= 30]
    if not numbers:
        st.info("No numeric values found. Use the table below to inspect your data.")
        return

    choices = ["Histogram", "Box plot"]
    if len(numbers) > 1:
        choices.append("Scatter plot")
    view = st.radio("Chart", choices, horizontal=True)
    # Suggest the most useful comparison for the bundled orders example.
    default = numbers.index("orders") if "orders" in numbers else 0
    controls = st.columns(3 if view == "Scatter plot" else 2)
    metric = controls[0].selectbox("Measure", numbers, index=default)
    group = controls[1].selectbox(
        "Group by", [None, *groups],
        format_func=lambda x: "All rows" if x is None else x,
    )
    if view == "Histogram":
        fig = px.histogram(frame, x=metric, color=group, barmode="group")
    elif view == "Box plot":
        fig = px.box(frame, y=metric, x=group, points="outliers")
    else:
        options = [n for n in numbers if n != metric]
        default = options.index("returns") if "returns" in options else 0
        other = controls[2].selectbox("Compare with", options, index=default)
        categories = frame[group].nunique() if group is not None else 0
        palette = ["#106B79", "#BE5118", "#5550A9", "#A43365", "#277244", "#735A21"]
        fig = px.scatter(
            frame, x=metric, y=other, color=group,
            symbol=group if categories <= 5 else None,
            color_discrete_sequence=palette if categories <= len(palette) else None,
        )
        fig.update_traces(marker_size=10, marker_opacity=0.88)
    fig.update_layout(margin=dict(t=20, l=10, b=10, r=10), height=360)
    st.plotly_chart(fig, width="stretch")


def main():
    st.set_page_config(page_title="CSV Explorer", layout="wide")
    st.title("CSV Explorer")
    upload = st.sidebar.file_uploader("Open a CSV", type="csv", max_upload_size=5)
    st.sidebar.caption("Use a UTF-8 file up to 5,000,000 bytes. Only upload data you can share with the server.")
    st.sidebar.download_button("Download sample", SAMPLE.read_bytes(), "sample.csv", "text/csv")
    if upload is None:
        st.caption("Demo · Six weeks of fictional store and online orders. Upload a CSV to replace it.")
    elif upload.size > MAX_BYTES:
        st.error("File exceeds 5 MB. Try a smaller extract.")
        return
    try:
        frame = read_table(SAMPLE if upload is None else upload)
    except ValueError as exc:
        st.error(str(exc))
        return

    rows, cols, nulls = st.columns(3)
    rows.metric("Rows", f"{len(frame):,}")
    cols.metric("Columns", len(frame.columns))
    nulls.metric("Missing cells", int(frame.isna().sum().sum()))
    visualize(frame)

    preview, summary, fields = st.tabs(["Preview", "Summary", "Columns"])
    preview.dataframe(frame.head(100), hide_index=True, width="stretch")
    summary.dataframe(frame.describe(include="all").T.astype(str), width="stretch")
    fields.dataframe(pd.DataFrame({"Type": frame.dtypes.astype(str),
                                   "Missing": frame.isna().sum(),
                                   "Distinct": frame.nunique()}), width="stretch")


if __name__ == "__main__":
    main()
