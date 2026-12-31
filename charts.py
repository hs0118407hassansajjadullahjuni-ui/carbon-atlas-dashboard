"""Matplotlib and Seaborn chart helpers used in the companion EDA workflow."""
import os
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", palette="crest")

def save_eda_charts(df, output_dir="artifacts"):
    os.makedirs(output_dir, exist_ok=True)
    if {"year", "co2"}.issubset(df.columns):
        series = df.groupby("year", as_index=False)["co2"].sum()
        fig, ax = plt.subplots(figsize=(10, 4))
        sns.lineplot(data=series, x="year", y="co2", ax=ax)
        ax.set(title="Annual CO₂ emissions over time", xlabel="Year", ylabel="Million tonnes")
        fig.tight_layout()
        fig.savefig(f"{output_dir}/annual_co2.png", dpi=150)
        plt.close(fig)
    if {"co2_per_capita", "continent"}.issubset(df.columns):
        fig, ax = plt.subplots(figsize=(10, 4))
        sns.boxplot(data=df, x="continent", y="co2_per_capita", ax=ax, showfliers=False)
        ax.set(title="Per-capita CO₂ distribution by continent", xlabel="Continent", ylabel="Tonnes per person")
        fig.tight_layout()
        fig.savefig(f"{output_dir}/co2_boxplot.png", dpi=150)
        plt.close(fig)
    numeric = df.select_dtypes(include="number").corr(numeric_only=True)
    if not numeric.empty:
        fig, ax = plt.subplots(figsize=(11, 8))
        sns.heatmap(numeric, cmap="vlag", center=0, ax=ax)
        ax.set_title("Correlation matrix of numeric indicators")
        fig.tight_layout()
        fig.savefig(f"{output_dir}/correlation_heatmap.png", dpi=150)
        plt.close(fig)
