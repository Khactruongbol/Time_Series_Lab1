"""Statistical operations used in the exercises."""

import numpy as np
import pandas as pd
from statsmodels.stats.diagnostic import acorr_ljungbox
from statsmodels.tsa.seasonal import STL
from statsmodels.tsa.stattools import acf, pacf


def correlations(series: pd.Series, partial: bool = False, lag: int = 40) -> pd.DataFrame:
    if lag < 1 or lag >= len(series) // 2:
        raise ValueError("Số lag phải nằm trong khoảng hợp lệ cho PACF.")
    if partial:
        values, bounds = pacf(series, nlags=lag, method="ywm", alpha=0.05)
    else:
        values, bounds = acf(series, nlags=lag, fft=True, alpha=0.05)
    return pd.DataFrame({
        "lag": np.arange(len(values)),
        "coefficient": values,
        "lower": bounds[:, 0] - values,
        "upper": bounds[:, 1] - values,
    })


def white_noise() -> pd.Series:
    return pd.Series(np.random.default_rng(42).normal(0, 1, 1000), name="noise")


def ljung_box(series: pd.Series, lags: list[int]) -> pd.DataFrame:
    return acorr_ljungbox(series, lags=lags, return_df=True).rename_axis("lag").reset_index()


def decompose(series: pd.Series) -> pd.DataFrame:
    if (series <= 0).any() or series.isna().any():
        raise ValueError("STL trên log cần chuỗi dương và đầy đủ.")
    logged = np.log(series)
    fit = STL(logged, period=12, robust=True).fit()
    return pd.DataFrame({
        "observed": fit.observed,
        "trend": fit.trend,
        "seasonal": fit.seasonal,
        "residual": fit.resid,
    }, index=series.index)


def missing_experiment(series: pd.Series) -> tuple[pd.DataFrame, pd.DataFrame]:
    positions = [17, 45, 66, 67, 68, 115]
    if len(series) <= max(positions):
        raise ValueError("Chuỗi quá ngắn cho các vị trí mô phỏng.")
    masked = series.copy()
    masked.iloc[positions] = np.nan
    forward = masked.ffill()
    interpolated = masked.interpolate(method="time", limit_area="inside")
    comparison = pd.DataFrame({
        "actual": series.iloc[positions],
        "forward": forward.iloc[positions],
        "interpolated": interpolated.iloc[positions],
    })
    comparison["forward_error"] = (comparison["actual"] - comparison["forward"]).abs()
    comparison["interpolation_error"] = (
        comparison["actual"] - comparison["interpolated"]
    ).abs()
    paths = pd.DataFrame({
        "actual": series,
        "masked": masked,
        "forward": forward,
        "interpolated": interpolated,
    })
    return comparison, paths


def outlier_flags(residual: pd.Series) -> pd.DataFrame:
    q1, q3 = residual.quantile([0.25, 0.75])
    spread = q3 - q1
    lower = q1 - 1.5 * spread
    upper = q3 + 1.5 * spread
    return pd.DataFrame({
        "residual": residual,
        "lower": lower,
        "upper": upper,
        "candidate": (residual < lower) | (residual > upper),
    })


def seasonal_views(series: pd.Series) -> tuple[pd.DataFrame, pd.DataFrame]:
    rolling = pd.DataFrame({
        "observed": series,
        "mean_12": series.rolling(12, min_periods=12).mean(),
        "std_12": series.rolling(12, min_periods=12).std(ddof=1),
    })
    matrix = pd.DataFrame({
        "month": series.index.month,
        "year": series.index.year,
        "value": series.to_numpy(),
    }).pivot(index="month", columns="year", values="value")
    return rolling, matrix
