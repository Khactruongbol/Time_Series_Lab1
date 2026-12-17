"""Run the full set of exercises."""

import argparse
import json
from pathlib import Path

import numpy as np

from .analysis import (
    correlations, decompose, ljung_box, missing_experiment, outlier_flags,
    seasonal_views, white_noise,
)
from .data import DEFAULT_DATA, load_series
from .plots import (
    correlation_plot, decomposition_plot, noise_plots, quality_plots,
    seasonal_plots, series_plot,
)


def run_lab(output: Path, data: Path = DEFAULT_DATA) -> dict:
    series = load_series(data)
    if output.exists() and any(output.iterdir()):
        raise FileExistsError(f"Thư mục kết quả không rỗng: {output}")
    output.mkdir(parents=True, exist_ok=True)

    acf = correlations(series)
    pacf = correlations(series, partial=True)
    noise = white_noise()
    noise_acf = correlations(noise)
    parts = decompose(series)
    residual_acf = correlations(parts["residual"])
    residual_test = ljung_box(parts["residual"], [12])
    noise_test = ljung_box(noise, [12, 40])
    comparison, paths = missing_experiment(series)
    flags = outlier_flags(parts["residual"])
    rolling, matrix = seasonal_views(series)

    tables = {
        "acf": acf,
        "pacf": pacf,
        "noise_acf": noise_acf,
        "noise_ljung_box": noise_test,
        "decomposition": parts,
        "residual_acf": residual_acf,
        "residual_ljung_box": residual_test,
        "missing_comparison": comparison,
        "missing_paths": paths,
        "outlier_flags": flags,
        "rolling": rolling,
        "month_year": matrix,
    }
    for name, table in tables.items():
        table.to_csv(output / f"{name}.csv", index=name not in {"acf", "pacf", "noise_acf",
                     "noise_ljung_box", "residual_acf", "residual_ljung_box"},
                     index_label="date" if name not in {"month_year"} else "month")

    series_plot(series, output / "overview.png")
    correlation_plot(acf, "AirPassengers ACF", output / "acf.png")
    correlation_plot(pacf, "AirPassengers PACF", output / "pacf.png")
    noise_plots(noise, noise_acf, acf, output)
    decomposition_plot(parts, output / "stl.png")
    quality_plots(paths, flags, output)
    seasonal_plots(rolling, matrix, output)

    summary = {
        "observations": len(series),
        "start": str(series.index.min().date()),
        "end": str(series.index.max().date()),
        "acf_lag_1": float(acf.loc[1, "coefficient"]),
        "acf_lag_12": float(acf.loc[12, "coefficient"]),
        "pacf_lag_2": float(pacf.loc[2, "coefficient"]),
        "noise_seed": 42,
        "noise_size": len(noise),
        "noise_ljung_box_p_lag_40": float(noise_test.loc[1, "lb_pvalue"]),
        "residual_ljung_box_p_lag_12": float(residual_test.loc[0, "lb_pvalue"]),
        "masked_points": len(comparison),
        "forward_mae": float(comparison["forward_error"].mean()),
        "interpolation_mae": float(comparison["interpolation_error"].mean()),
        "outlier_candidates": int(flags["candidate"].sum()),
        "seasonal_period": 12,
        "rolling_window": 12,
        "correlation_lags": 40,
    }
    (output / "summary.json").write_text(
        json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA)
    parser.add_argument("--output", type=Path, default=Path("outputs/lab1"))
    args = parser.parse_args()
    summary = run_lab(args.output, args.data)
    print(json.dumps(summary, indent=2, ensure_ascii=True))
    print("Output:", ascii(str(args.output.resolve())))
