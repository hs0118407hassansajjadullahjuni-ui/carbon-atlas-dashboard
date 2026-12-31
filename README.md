# Carbon Atlas — Global CO₂ Emissions Explorer

Interactive, responsive CO₂ data dashboard with ten visualizations, linked filters, KPI summaries, and a Python EDA workflow.

## Dataset
- Source: Our World in Data, CO₂ and greenhouse gas emissions: https://ourworldindata.org/datasets/emissions/owid-co2
- CSV: https://catalog.ourworldindata.org/emissions/owid_co2/owid_co2.csv
- Attribution: Global Carbon Budget and underlying providers, with major processing by Our World in Data.
- Licensing: OWID materials are CC BY 4.0; check underlying provider terms before redistributing source data.

The source CSV is not included in this repository yet. Run `python download_data.py` to download it into `data/owid_co2.csv`. The dashboard also loads the public CSV directly in the browser.

## Project structure
- `index.html` — interactive browser dashboard
- `app.py` — local static HTTP server
- `filters.py` — Pandas cleaning and filtering
- `charts.py` — Matplotlib/Seaborn chart helpers
- `download_data.py` — source data downloader
- `notebooks/analysis.ipynb` — EDA notebook
- `data/` — downloaded dataset (not committed; see .gitignore)

## Run locally
1. Install Python 3.10+.
2. Run `pip install -r requirements.txt`.
3. Download data with `python download_data.py`.
4. Start the local server: `python app.py`.
5. Open http://localhost:8501.
6. Open `notebooks/analysis.ipynb` in Jupyter for EDA.

## Dashboard
Ten charts: regional emissions share, per-capita histogram, annual trend, top emitters, GDP vs CO₂ scatter, per-capita box plot, correlation heatmap, cumulative trend, country record counts, and violin distribution.

Controls include year, region, country, metric, numeric threshold, keyword search, and reset.

## Cleaning
The Python workflow removes exact duplicates, parses key numeric columns, drops rows without year, trims text categories, and reports before/after quality metrics. Missing indicators are retained and excluded only where a chart requires values.

Correlations are descriptive associations, not causal evidence. Compare like-for-like years and note missing data.

## Deployment
Live dashboard: https://carbon-atlas-dashboard.vercel.app

Educational project; not an official Our World in Data product.
