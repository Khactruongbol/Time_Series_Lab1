"""Figures for the lab."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def save(fig, path: Path) -> None:
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def series_plot(series: pd.Series, path: Path) -> None:
    fig, ax = plt.subplots(figsize=(10, 4))
    series.plot(ax=ax, title="AirPassengers", ylabel="Passengers (thousands)")
    ax.set_xlabel("Date")
    save(fig, path)


def correlation_plot(table: pd.DataFrame, title: str, path: Path) -> None:
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.vlines(table["lag"], 0, table["coefficient"])
    ax.fill_between(table["lag"], table["lower"], table["upper"], alpha=0.2)
    ax.axhline(0, color="black", linewidth=0.7)
    ax.set(title=title, xlabel="Lag", ylabel="Coefficient")
    save(fig, path)


def noise_plots(noise: pd.Series, acf_noise: pd.DataFrame,
                acf_data: pd.DataFrame, folder: Path) -> None:
    fig, ax = plt.subplots(figsize=(10, 3))
    noise.plot(ax=ax, title="Gaussian white noise", xlabel="Observation")
    save(fig, folder / "noise_series.png")
    fig, axes = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
    for ax, table, title in zip(axes, [acf_data, acf_noise],
                                ["AirPassengers ACF", "White noise ACF"]):
        ax.vlines(table["lag"], 0, table["coefficient"])
        ax.fill_between(table["lag"], table["lower"], table["upper"], alpha=0.2)
        ax.set_title(title)
    axes[-1].set_xlabel("Lag")
    save(fig, folder / "noise_comparison.png")


def decomposition_plot(parts: pd.DataFrame, path: Path) -> None:
    fig, axes = plt.subplots(4, 1, figsize=(10, 8), sharex=True)
    for ax, name in zip(axes, parts.columns):
        parts[name].plot(ax=ax, ylabel=name)
    fig.suptitle("STL on natural logarithms")
    save(fig, path)


def quality_plots(paths: pd.DataFrame, flags: pd.DataFrame, folder: Path) -> None:
    fig, ax = plt.subplots(figsize=(10, 4))
    paths[["actual", "masked"]].plot(ax=ax, title="Simulated missing values")
    save(fig, folder / "missing_before.png")
    fig, ax = plt.subplots(figsize=(10, 4))
    paths[["actual", "forward", "interpolated"]].plot(ax=ax, title="Missing-value treatments")
    save(fig, folder / "missing_after.png")
    fig, ax = plt.subplots(figsize=(10, 4))
    paths["actual"].plot(ax=ax, title="Residual IQR candidates")
    selected = paths.loc[flags["candidate"], "actual"]
    if not selected.empty:
        selected.plot(ax=ax, style="ro", label="Candidate")
    ax.legend()
    save(fig, folder / "outliers.png")


def seasonal_plots(rolling: pd.DataFrame, matrix: pd.DataFrame, folder: Path) -> None:
    fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    rolling[["observed", "mean_12"]].plot(ax=axes[0], title="Trailing mean, 12 months")
    rolling["std_12"].plot(ax=axes[1], title="Trailing standard deviation")
    save(fig, folder / "rolling.png")
    fig, ax = plt.subplots(figsize=(10, 5))
    for year in matrix.columns:
        ax.plot(matrix.index, matrix[year], label=str(year))
    ax.set(title="Monthly pattern by year", xlabel="Month", ylabel="Passengers (thousands)")
    ax.legend(ncol=3)
    save(fig, folder / "seasonal.png")
    fig, ax = plt.subplots(figsize=(10, 5))
    image = ax.imshow(matrix.to_numpy(), aspect="auto", origin="lower")
    ax.set_xticks(range(len(matrix.columns)), matrix.columns, rotation=45)
    ax.set_yticks(range(12), matrix.index)
    ax.set(title="Monthly passenger totals", xlabel="Year", ylabel="Month")
    fig.colorbar(image, ax=ax, label="Passengers (thousands)")
    save(fig, folder / "heatmap.png")
