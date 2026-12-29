"""The cleaning and the two plots behind the freeCodeCamp medical-data-visualizer project."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

df = pd.read_csv("medical_examination.csv")

# A BMI above 25 is the overweight flag the project asks for.
df["overweight"] = (df["weight"] / ((df["height"] / 100) ** 2) > 25).astype(int)

# Cholesterol and glucose are recorded on a 1-3 scale; the project wants normal (0) / above normal (1).
df["cholesterol"] = (df["cholesterol"] > 1).astype(int)
df["gluc"] = (df["gluc"] > 1).astype(int)

CATEGORIES = ["cholesterol", "gluc", "smoke", "alco", "active", "overweight"]

# The official test module reads the x tick labels in alphabetical order, which is
# seaborn's default, so the plot is drawn without a custom order.


def cat_data():
    """One row per (cardio, variable, value) with its count, which is what the bar plot draws."""
    melted = pd.melt(df, id_vars=["cardio"], value_vars=CATEGORIES)
    counted = melted.groupby(["cardio", "variable", "value"]).size().reset_index(name="total")
    return counted


def draw_cat_plot():
    counted = cat_data()
    grid = sns.catplot(
        data=counted, x="variable", y="total", hue="value",
        col="cardio", kind="bar", height=5, aspect=1.2,
    )
    grid.set_axis_labels("variable", "total")
    fig = grid.fig
    fig.savefig("catplot.png")
    return fig


def clean_for_heat_map():
    """Drop impossible blood pressure values and the height and weight outliers."""
    clean = df[
        (df["ap_lo"] <= df["ap_hi"])
        & (df["height"] >= df["height"].quantile(0.025))
        & (df["height"] <= df["height"].quantile(0.975))
        & (df["weight"] >= df["weight"].quantile(0.025))
        & (df["weight"] <= df["weight"].quantile(0.975))
    ].copy()
    return clean


def draw_heat_map():
    clean = clean_for_heat_map()
    correlation = clean.corr()
    mask = np.triu(np.ones_like(correlation, dtype=bool))

    fig, ax = plt.subplots(figsize=(12, 10))
    sns.heatmap(correlation, mask=mask, annot=True, fmt=".1f", center=0,
                square=True, linewidths=0.5, cbar_kws={"shrink": 0.5}, ax=ax)
    fig.savefig("heatmap.png")
    return fig


if __name__ == "__main__":
    print(f"{len(df)} rows read")
    print(f"overweight flag set on {int(df['overweight'].sum())} rows")
    print(f"{len(clean_for_heat_map())} rows survive the heat map cleaning")
    draw_cat_plot()
    draw_heat_map()
    print("wrote catplot.png and heatmap.png")
