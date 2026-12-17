"""Execute one learning stage at a time."""

import argparse
import hashlib
import json
from pathlib import Path

from .analysis import (
    correlations, decompose, ljung_box, missing_experiment, outlier_flags,
    seasonal_views, white_noise,
)
from .data import DEFAULT_DATA, load_series
from .plots import (
    correlation_plot, decomposition_plot, noise_plots, quality_plots,
    seasonal_plots, series_plot,
)


def execute_stage(stage: int, run: Path) -> Path:
    if stage not in range(6):
        raise ValueError("Chặng hợp lệ là 0 đến 5.")
    series = load_series()
    digest = hashlib.sha256(DEFAULT_DATA.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    target = run / f"E{stage}"
    if target.exists():
        raise FileExistsError(f"Chặng đã tồn tại: {target}")
    if stage > 0 and not (run / f"E{stage - 1}" / "complete.json").is_file():
        raise RuntimeError(f"Cần hoàn tất E{stage - 1} trước.")
    if stage > 0:
        previous = json.loads((run / f"E{stage - 1}" / "complete.json").read_text(encoding="utf-8"))
        if previous["sha256"] != digest:
            raise RuntimeError("Dữ liệu đã thay đổi giữa các chặng.")
    target.mkdir(parents=True)

    def write(name, frame, index=True):
        frame.to_csv(target / f"{name}.csv", index=index)

    if stage == 0:
        info = {
            "rows": len(series),
            "start": str(series.index[0].date()),
            "end": str(series.index[-1].date()),
            "frequency": series.index.freqstr,
            "missing": int(series.isna().sum()),
        }
        (target / "dataset_check.json").write_text(
            json.dumps(info, indent=2) + "\n", encoding="utf-8"
        )
    elif stage == 1:
        acf = correlations(series)
        pacf = correlations(series, partial=True)
        write("acf", acf, False)
        write("pacf", pacf, False)
        series_plot(series, target / "overview.png")
        correlation_plot(acf, "AirPassengers ACF", target / "acf.png")
        correlation_plot(pacf, "AirPassengers PACF", target / "pacf.png")
    elif stage == 2:
        noise = white_noise()
        acf_noise = correlations(noise)
        acf_data = correlations(series)
        write("noise_acf", acf_noise, False)
        write("ljung_box", ljung_box(noise, [12, 40]), False)
        noise_plots(noise, acf_noise, acf_data, target)
    elif stage == 3:
        parts = decompose(series)
        write("decomposition", parts)
        write("residual_acf", correlations(parts["residual"]), False)
        write("ljung_box", ljung_box(parts["residual"], [12]), False)
        decomposition_plot(parts, target / "stl.png")
    elif stage == 4:
        parts = decompose(series)
        comparison, paths = missing_experiment(series)
        flags = outlier_flags(parts["residual"])
        write("missing_comparison", comparison)
        write("missing_paths", paths)
        write("outlier_flags", flags)
        quality_plots(paths, flags, target)
    elif stage == 5:
        rolling, matrix = seasonal_views(series)
        write("rolling", rolling)
        write("month_year", matrix)
        seasonal_plots(rolling, matrix, target)

    (target / "complete.json").write_text(
        json.dumps({"stage": stage, "rows": len(series), "sha256": digest}) + "\n",
        encoding="utf-8",
    )
    return target


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", type=int, choices=range(6))
    parser.add_argument("--run", type=Path, required=True)
    args = parser.parse_args()
    print(ascii(str(execute_stage(args.stage, args.run).resolve())))


if __name__ == "__main__":
    main()
