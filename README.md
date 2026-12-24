# CSV Explorer

[![Tests](https://github.com/shiva2204/Data-Analytics-Dashboard/actions/workflows/tests.yml/badge.svg)](https://github.com/shiva2204/Data-Analytics-Dashboard/actions/workflows/tests.yml)

Explore a CSV in a local Streamlit app. The dashboard starts with [12 fictional order summaries](sample.csv) across six weeks, so you can try every chart before uploading a file.

![Orders and returns by channel in the six-week sample](scatter-preview.png)

## Quick start

Use Python 3.12. Run the following in a terminal.

```sh
git clone https://github.com/shiva2204/Data-Analytics-Dashboard.git
cd Data-Analytics-Dashboard
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run dashboard.py
```

On Windows PowerShell, replace the activation command with `.venv\Scripts\Activate.ps1`. On macOS, use `python3` to create the environment if needed.

## Try it in a minute

1. Check that the demo shows **12 rows**, **4 columns** and **0 missing cells**.
2. Select **Scatter plot**, set **Measure** to `orders`, **Compare with** to `returns` and **Group by** to `channel`.
3. Compare the online and store points. For example, the online row with 72 orders has 6 returns.
4. Switch to **Box plot** to compare the spread of orders by channel, or **Histogram** to see frequency.

The preview shows the first 100 rows. The summary, missing counts and charts use the full input. Grouping is available for nonnumeric fields with up to 30 distinct values. Scatter plots require two numeric fields. Text-only tables still show the preview, summary and column details.

## Bring your own data

Choose a comma-separated UTF-8 file with a header, at least one data row and a size up to 5 MB (5,000,000 bytes). Clear the upload to return to the demo. Streamlit processes uploaded files on the machine running the app. Use synthetic data on shared servers and in public issues.

## Test and contribute

```sh
python -m unittest -v
```

Streamlit AppTest checks chart selection, text-only data, a single numeric column, missing values, malformed files and the upload limit. To [report a bug](https://github.com/shiva2204/Data-Analytics-Dashboard/issues), include your Python version, a tiny fictional CSV, the chart settings and the result you expected.

[MIT license](LICENSE)
