import numpy as np
import pandas as pd
import pytest

from tslab.analysis import (
    correlations,
    decompose,
    missing_experiment,
    outlier_flags,
    seasonal_views,
    white_noise,
)
from tslab.data import load_series
from tslab.run import run_lab
from tslab.stage import execute_stage


def test_monthly_series():
    series = load_series()
    assert len(series) == 144
    assert series.index[0] == pd.Timestamp("1949-01-01")
    assert series.index[-1] == pd.Timestamp("1960-12-01")
    assert series.index.freqstr == "MS"
    assert series.notna().all()
    assert (series > 0).all()


def test_changed_data_is_rejected(tmp_path):
    path = tmp_path / "changed.csv"
    path.write_text("rownames,time,value\n1,1949,10\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Checksum"):
        load_series(path)


def test_correlations_and_noise():
    series = load_series()
    acf = correlations(series)
    pacf = correlations(series, partial=True)
    assert acf["lag"].tolist() == list(range(41))
    assert acf.loc[0, "coefficient"] == pytest.approx(1)
    assert pacf.loc[0, "coefficient"] == pytest.approx(1)
    pd.testing.assert_series_equal(white_noise(), white_noise())
    assert len(white_noise()) == 1000


def test_stl_reconstruction():
    parts = decompose(load_series())
    np.testing.assert_allclose(
        parts["observed"],
        parts["trend"] + parts["seasonal"] + parts["residual"],
        atol=1e-10,
    )


def test_missing_experiment_preserves_input():
    series = load_series()
    original = series.copy()
    comparison, paths = missing_experiment(series)
    assert len(comparison) == 6
    assert paths["masked"].isna().sum() == 6
    assert paths[["forward", "interpolated"]].notna().all().all()
    pd.testing.assert_series_equal(series, original)
    assert (comparison[["forward_error", "interpolation_error"]] >= 0).all().all()


def test_outliers_and_seasonal_views():
    series = load_series()
    flags = outlier_flags(decompose(series)["residual"])
    assert flags.index.equals(series.index)
    assert flags["candidate"].dtype == bool
    rolling, matrix = seasonal_views(series)
    assert rolling["mean_12"].isna().sum() == 11
    assert rolling["std_12"].isna().sum() == 11
    assert matrix.shape == (12, 12)
    assert matrix.notna().all().all()


def test_full_run(tmp_path):
    output = tmp_path / "run"
    summary = run_lab(output)
    assert summary["observations"] == 144
    assert summary["masked_points"] == 6
    for name in ["summary.json", "acf.csv", "stl.png", "heatmap.png", "outliers.png"]:
        assert (output / name).is_file()
    with pytest.raises(FileExistsError):
        run_lab(output)


def test_stage_order(tmp_path):
    run = tmp_path / "stages"
    with pytest.raises(RuntimeError, match="E0"):
        execute_stage(1, run)
    execute_stage(0, run)
    assert (run / "E0/complete.json").is_file()
    with pytest.raises(FileExistsError):
        execute_stage(0, run)
