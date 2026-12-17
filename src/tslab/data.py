"""Read and validate the monthly passenger series."""

import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
DEFAULT_DATA = DATA_DIR / "air_passengers.csv"


def load_series(path: Path = DEFAULT_DATA) -> pd.Series:
    manifest = json.loads((DATA_DIR / "manifest.json").read_text(encoding="utf-8"))
    content = path.read_bytes().replace(b"\r\n", b"\n")
    if hashlib.sha256(content).hexdigest() != manifest["sha256"]:
        raise ValueError("Checksum dữ liệu không khớp.")
    frame = pd.read_csv(path)
    if list(frame.columns) != ["rownames", "time", "value"] or len(frame) != 144:
        raise ValueError("Dữ liệu phải có 144 dòng và đúng ba cột.")
    if not np.array_equal(frame["rownames"], np.arange(1, 145)):
        raise ValueError("Thứ tự dòng không hợp lệ.")
    expected_time = 1949 + np.arange(144) / 12
    if not np.allclose(frame["time"], expected_time, rtol=0, atol=1e-9):
        raise ValueError("Trục thời gian không theo tháng liên tục.")
    values = pd.to_numeric(frame["value"], errors="raise").to_numpy(dtype=float)
    if not np.isfinite(values).all() or (values <= 0).any():
        raise ValueError("Giá trị phải hữu hạn và dương.")
    dates = pd.date_range("1949-01-01", periods=144, freq="MS", name="date")
    return pd.Series(values, index=dates, name="passengers_thousands")
