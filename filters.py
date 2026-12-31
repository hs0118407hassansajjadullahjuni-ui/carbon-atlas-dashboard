"""Reusable Pandas cleaning and filter functions for the OWID CO2 dataset."""
import pandas as pd

NUMERIC_CANDIDATES = ["year", "co2", "co2_per_capita", "population", "gdp", "coal_co2", "oil_co2", "gas_co2", "cement_co2"]

def load_and_clean(path: str):
    raw = pd.read_csv(path, low_memory=False)
    report = {"rows_before": len(raw), "columns": len(raw.columns), "missing_before": int(raw.isna().sum().sum()), "duplicates_removed": int(raw.duplicated().sum())}
    df = raw.drop_duplicates().copy()
    for col in NUMERIC_CANDIDATES:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    if "year" in df:
        df = df[df["year"].notna()].copy()
        df["year"] = df["year"].astype(int)
    for col in ["country", "iso_code", "continent"]:
        if col in df:
            df[col] = df[col].astype("string").str.strip()
    report.update({"rows_after": len(df), "missing_after": int(df.isna().sum().sum()), "columns_after": len(df.columns)})
    return df, report

def apply_filters(df, *, year_max=None, continent=None, countries=None, numeric_column="co2_per_capita", numeric_max=None, keyword=None):
    out = df.copy()
    if year_max is not None and "year" in out:
        out = out[out.year <= year_max]
    if continent and continent != "all" and "continent" in out:
        out = out[out.continent == continent]
    if countries and "country" in out:
        out = out[out.country.isin(countries)]
    if numeric_max is not None and numeric_column in out:
        out = out[out[numeric_column].isna() | (out[numeric_column] <= numeric_max)]
    if keyword:
        cols = [c for c in ["country", "continent", "iso_code"] if c in out]
        if cols:
            mask = pd.Series(False, index=out.index)
            for col in cols:
                mask |= out[col].fillna("").str.contains(keyword, case=False, regex=False)
            out = out[mask]
    return out
