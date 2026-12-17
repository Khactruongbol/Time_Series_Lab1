"""Build and optionally execute the Lab 1 notebook."""

import argparse
from pathlib import Path
from textwrap import dedent

import nbformat as nb
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks" / "lab_01_exploration.ipynb"


def build():
    notebook = nb.v4.new_notebook()
    notebook.metadata.kernelspec = {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3",
    }

    def markdown(text):
        notebook.cells.append(nb.v4.new_markdown_cell(dedent(text).strip()))

    def code(text):
        notebook.cells.append(nb.v4.new_code_cell(dedent(text).strip()))

    markdown("""
    # Lab 1 — Khám phá chuỗi thời gian

    ## Mục tiêu

    Phân tích lượng hành khách hàng không theo tháng để nhận diện xu hướng,
    mùa vụ, tương quan theo độ trễ và những vấn đề chất lượng dữ liệu.

    Bài gồm các phần

    1. Dữ liệu và chỉ mục thời gian.
    2. ACF và PACF.
    3. White noise.
    4. Phân rã STL.
    5. Dữ liệu thiếu và ngoại lai.
    6. Thống kê trượt và trực quan hóa mùa vụ.
    7. Báo cáo đánh giá.

    Đơn vị quan sát là nghìn hành khách quốc tế mỗi tháng.
    """)
    code("""
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    import hashlib
    import json
    from IPython.display import display, Markdown
    from statsmodels.tsa.stattools import acf, pacf
    from statsmodels.tsa.seasonal import STL
    from statsmodels.stats.diagnostic import acorr_ljungbox
    from tslab.data import DEFAULT_DATA

    plt.rcParams.update({"figure.dpi": 110, "axes.grid": True})
    pd.set_option("display.max_rows", 12)
    """)
    markdown("""
    ## 1. Dữ liệu và trục thời gian

    Một chuỗi thời gian gồm các giá trị gắn với thời điểm có thứ tự. Trong bài này,
    mỗi điểm là tổng của một tháng. Chỉ mục đều theo tháng cho phép lag 12 tương
    ứng với cùng tháng năm trước.

    Hàm đọc đối chiếu checksum, thứ tự dòng, năm thập phân và giá trị quan sát.
    """)
    code("""
    manifest = json.loads(DEFAULT_DATA.with_name("manifest.json").read_text(encoding="utf-8"))
    raw_bytes = DEFAULT_DATA.read_bytes().replace(bytes([13, 10]), bytes([10]))
    assert hashlib.sha256(raw_bytes).hexdigest() == manifest["sha256"]
    raw = pd.read_csv(DEFAULT_DATA)
    assert list(raw.columns) == ["rownames", "time", "value"] and len(raw) == 144
    assert np.array_equal(raw["rownames"], np.arange(1, 145))
    assert np.allclose(raw["time"], 1949 + np.arange(144) / 12, rtol=0, atol=1e-9)
    assert np.isfinite(raw["value"]).all() and (raw["value"] > 0).all()
    dates = pd.date_range("1949-01-01", periods=144, freq="MS", name="date")
    passengers = pd.Series(raw["value"].to_numpy(dtype=float), index=dates,
                           name="passengers_thousands")
    display(passengers.head().to_frame())
    passengers.info()
    display(pd.Series({
        "Số tháng": len(passengers),
        "Tháng đầu": str(passengers.index.min().date()),
        "Tháng cuối": str(passengers.index.max().date()),
        "Tần suất": passengers.index.freqstr,
        "Giá trị thiếu": int(passengers.isna().sum()),
        "Timestamp trùng": int(passengers.index.duplicated().sum()),
    }).to_frame("Kết quả"))
    """)
    code("""
    fig, ax = plt.subplots(figsize=(11, 4))
    passengers.plot(ax=ax, color="steelblue")
    ax.set(title="AirPassengers theo tháng", xlabel="Thời gian",
           ylabel="Nghìn hành khách")
    plt.tight_layout()
    plt.show()
    """)
    markdown("""
    Đường thời gian cho thấy mức hành khách tăng về dài hạn. Các đỉnh lặp theo
    năm và biên độ dao động lớn hơn ở những năm cuối.

    ## 2. ACF và PACF

    **ACF** đo tương quan giữa chuỗi và phiên bản trễ k kỳ của nó.
    Với chuỗi dừng yếu, hệ số tổng thể là hiệp phương sai tại lag k chia cho
    phương sai của chuỗi.

    **PACF** đo tương quan ở lag k sau khi loại ảnh hưởng tuyến tính của các
    lag trung gian. Cả hai đồ thị dùng lag 0–40 và dải tham chiếu 95%.
    Lag 0 bằng 1 đối với chuỗi không hằng.
    """)
    code("""
    def correlation_table(series, partial=False, lag=40):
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

    acf_table = correlation_table(passengers)
    pacf_table = correlation_table(passengers, partial=True)
    selected = [0, 1, 2, 12, 24, 36, 40]
    display(acf_table.loc[selected, ["lag", "coefficient"]].rename(
        columns={"coefficient": "ACF"}
    ).merge(pacf_table.loc[selected, ["lag", "coefficient"]].rename(
        columns={"coefficient": "PACF"}
    ), on="lag").round(4))
    """)
    code("""
    def draw_correlation(table, title):
        fig, ax = plt.subplots(figsize=(10, 3.5))
        ax.vlines(table["lag"], 0, table["coefficient"], color="steelblue")
        ax.fill_between(table["lag"], table["lower"], table["upper"],
                        color="steelblue", alpha=0.18)
        ax.axhline(0, color="black", linewidth=0.7)
        ax.set(title=title, xlabel="Lag", ylabel="Hệ số")
        plt.tight_layout()
        plt.show()

    draw_correlation(acf_table, "ACF của AirPassengers")
    draw_correlation(pacf_table, "PACF của AirPassengers")
    """)
    markdown("""
    ACF lag 1 cao và giảm chậm khi tăng lag. Các lag 12, 24 và 36 cần được
    đối chiếu với mẫu theo năm trên đồ thị chuỗi. Xu hướng làm tương quan của
    chuỗi gốc cao ở nhiều lag, vì vậy chưa thể chọn bậc mô hình từ các hệ số này.

    ## 3. White noise

    Nhiễu trắng theo nghĩa yếu có trung bình không đổi, phương sai hữu hạn
    không đổi và hiệp phương sai bằng 0 ở mọi lag khác 0.
    Ví dụ mô phỏng dùng các mẫu Gaussian độc lập, trung bình 0 và độ lệch chuẩn 1.
    Seed 42 giúp tái lập chuỗi.
    """)
    code("""
    noise = pd.Series(np.random.default_rng(42).normal(0, 1, 1000), name="noise")
    noise_acf = correlation_table(noise)
    noise_test = acorr_ljungbox(noise, lags=[12, 40], return_df=True).rename_axis("lag").reset_index()
    display(noise_test.round(5))
    """)
    code("""
    fig, ax = plt.subplots(figsize=(11, 3))
    noise.plot(ax=ax, color="slategray", linewidth=0.8)
    ax.set(title="Nhiễu Gaussian mô phỏng", xlabel="Quan sát", ylabel="Giá trị")
    plt.tight_layout()
    plt.show()
    fig, axes = plt.subplots(2, 1, figsize=(10, 6), sharex=True)
    for ax, table, title in zip(
        axes, [acf_table, noise_acf], ["ACF AirPassengers", "ACF white noise"]
    ):
        ax.vlines(table["lag"], 0, table["coefficient"], color="steelblue")
        ax.fill_between(table["lag"], table["lower"], table["upper"], alpha=0.18)
        ax.set(title=title, ylabel="Hệ số")
    axes[-1].set_xlabel("Lag")
    plt.tight_layout()
    plt.show()
    """)
    markdown("""
    1. ACF của nhiễu mô phỏng dao động quanh 0 ở các lag khác 0.
    2. Một số hệ số mẫu có thể vượt dải 95% do ngẫu nhiên.
    3. AirPassengers có tương quan kéo dài rõ hơn.
    4. Ljung–Box kiểm tra đồng thời các tự tương quan đến lag đã chọn.
    5. P-value lớn của nhiễu mô phỏng cho thấy chưa đủ bằng chứng bác bỏ giả
       thuyết không có tự tương quan đến lag đó.
    """)
    markdown("""
    ## 4. Phân rã STL

    Phân rã tách chuỗi thành xu hướng, mùa vụ và phần dư. Mô hình cộng có dạng
    Y = T + S + R. Khi biên độ mùa vụ tăng theo mức chuỗi, phép log có thể
    giúp biểu diễn các thành phần trên thang cộng.

    Bài này dùng log tự nhiên và STL robust với chu kỳ 12. Các thành phần bên
    dưới đều ở thang log. Phần dư cần được kiểm tra thêm bằng ACF và Ljung–Box.
    """)
    code("""
    logged = np.log(passengers)
    fitted = STL(logged, period=12, robust=True).fit()
    parts = pd.DataFrame({
        "observed": fitted.observed,
        "trend": fitted.trend,
        "seasonal": fitted.seasonal,
        "residual": fitted.resid,
    }, index=passengers.index)
    reconstructed = parts["trend"] + parts["seasonal"] + parts["residual"]
    np.testing.assert_allclose(parts["observed"], reconstructed, atol=1e-10)
    display(parts.head().round(5))
    print("Sai số tái dựng lớn nhất:", float((parts["observed"] - reconstructed).abs().max()))
    """)
    code("""
    fig, axes = plt.subplots(4, 1, figsize=(11, 8), sharex=True)
    for ax, column in zip(axes, parts.columns):
        parts[column].plot(ax=ax, linewidth=1.1)
        ax.set_ylabel(column)
    fig.suptitle("STL trên log tự nhiên")
    plt.tight_layout()
    plt.show()
    """)
    code("""
    residual_acf = correlation_table(parts["residual"])
    residual_test = acorr_ljungbox(parts["residual"], lags=[12], return_df=True).rename_axis("lag").reset_index()
    draw_correlation(residual_acf, "ACF của residual STL")
    display(residual_test.round(7))
    """)
    markdown("""
    Trend tăng trên thang log. Thành phần seasonal thể hiện mẫu lặp theo năm.
    P-value của residual tại lag 12 nhỏ hơn 0,05, cho thấy còn bằng chứng tự
    tương quan sau phân rã.
    """)
    markdown("""
    ## 5. Chất lượng dữ liệu

    ### 5.1. Dữ liệu thiếu

    Dữ liệu gốc không có giá trị thiếu. Để đánh giá cách xử lý, bài che sáu điểm
    trên bản sao, gồm các điểm rời và một đoạn ba tháng. Giá trị thật được giữ
    để tính sai số.

    Forward-fill dùng quan sát hợp lệ gần nhất trước điểm thiếu. Nội suy theo
    thời gian dùng các quan sát ở hai phía. MAE là trung bình của sai số tuyệt
    đối tại các vị trí đã che.
    """)
    code("""
    positions = [17, 45, 66, 67, 68, 115]
    masked = passengers.copy()
    masked.iloc[positions] = np.nan
    forward = masked.ffill()
    interpolated = masked.interpolate(method="time", limit_area="inside")
    paths = pd.DataFrame({"actual": passengers, "masked": masked,
                          "forward": forward, "interpolated": interpolated})
    comparison = paths.iloc[positions][["actual", "forward", "interpolated"]].copy()
    comparison["forward_error"] = (comparison["actual"] - comparison["forward"]).abs()
    comparison["interpolation_error"] = (
        comparison["actual"] - comparison["interpolated"]
    ).abs()
    display(comparison.round(3))
    mae = comparison[["forward_error", "interpolation_error"]].mean()
    display(mae.to_frame("MAE (nghìn hành khách)").round(3))
    """)
    code("""
    fig, axes = plt.subplots(2, 1, figsize=(11, 7), sharex=True)
    paths[["actual", "masked"]].plot(ax=axes[0], linewidth=1)
    axes[0].set(title="Chuỗi gốc và chuỗi bị che", ylabel="Nghìn hành khách")
    paths[["actual", "forward", "interpolated"]].plot(ax=axes[1], linewidth=1)
    axes[1].set(title="Hai cách điền", ylabel="Nghìn hành khách")
    plt.tight_layout()
    plt.show()
    """)
    markdown("""
    So sánh MAE chỉ phản ánh sáu điểm đã chọn. Nội suy hai phía sử dụng thông
    tin tương lai, vì vậy kết quả này phù hợp với phân tích lịch sử. Khi dự báo
    theo thời gian thực, cần xét thông tin có sẵn tại thời điểm dự báo.

    ### 5.2. Ứng viên ngoại lai

    IQR bằng Q3 − Q1. Điểm ngoài khoảng từ Q1 − 1,5 × IQR đến
    Q3 + 1,5 × IQR được đánh dấu trên residual log. Dùng residual giúp giảm
    ảnh hưởng của xu hướng và mùa vụ khi tìm điểm khác biệt.
    """)
    code("""
    residual = parts["residual"]
    q1, q3 = residual.quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    flags = pd.DataFrame({
        "residual": residual,
        "lower": lower,
        "upper": upper,
        "candidate": (residual < lower) | (residual > upper),
    })
    candidates = flags.loc[flags["candidate"]].copy()
    candidates["passengers"] = passengers.loc[candidates.index]
    print("Số ứng viên:", len(candidates))
    display(candidates.round(5))
    """)
    code("""
    fig, ax = plt.subplots(figsize=(11, 4))
    passengers.plot(ax=ax, color="steelblue", label="Chuỗi gốc")
    candidates["passengers"].plot(ax=ax, style="ro", label="Ứng viên IQR")
    ax.set(title="Các điểm cần xem xét", xlabel="Thời gian", ylabel="Nghìn hành khách")
    ax.legend()
    plt.tight_layout()
    plt.show()
    """)
    markdown("""
    Các điểm được đánh dấu cần đối chiếu với bối cảnh. Một điểm vượt ngưỡng
    có thể là biến động thật. Chuỗi gốc được giữ nguyên.

    ## 6. Thống kê trượt và mùa vụ

    Rolling mean 12 tháng mô tả mức trung bình gần đây. Rolling std mô tả
    độ phân tán trong cùng cửa sổ. Cửa sổ dùng tháng hiện tại và 11 tháng trước,
    với độ lệch chuẩn mẫu. Mười một tháng đầu chưa đủ quan sát.
    """)
    code("""
    rolling = pd.DataFrame({
        "observed": passengers,
        "mean_12": passengers.rolling(12, min_periods=12).mean(),
        "std_12": passengers.rolling(12, min_periods=12).std(ddof=1),
    })
    month_year = pd.DataFrame({
        "month": passengers.index.month,
        "year": passengers.index.year,
        "value": passengers.to_numpy(),
    }).pivot(index="month", columns="year", values="value")
    display(rolling.head(15).round(2))
    display(month_year.round(1))
    """)
    code("""
    fig, axes = plt.subplots(2, 1, figsize=(11, 6), sharex=True)
    rolling[["observed", "mean_12"]].plot(ax=axes[0])
    axes[0].set(title="Mức chuỗi và trung bình trượt", ylabel="Nghìn hành khách")
    rolling["std_12"].plot(ax=axes[1], color="darkorange")
    axes[1].set(title="Độ lệch chuẩn trượt", ylabel="Nghìn hành khách")
    plt.tight_layout()
    plt.show()
    """)
    markdown("""
    Seasonal plot đặt tháng trên trục ngang và biểu diễn mỗi năm bằng một
    đường. Heatmap đặt tháng theo hàng, năm theo cột và dùng màu để biểu thị
    lượng hành khách.
    """)
    code("""
    fig, ax = plt.subplots(figsize=(11, 5))
    for year in month_year.columns:
        ax.plot(month_year.index, month_year[year], label=str(year))
    ax.set(title="Mẫu theo tháng của từng năm", xlabel="Tháng",
           ylabel="Nghìn hành khách", xticks=range(1, 13))
    ax.legend(ncol=3, fontsize=8)
    plt.tight_layout()
    plt.show()
    """)
    code("""
    fig, ax = plt.subplots(figsize=(10, 5))
    image = ax.imshow(month_year.to_numpy(), aspect="auto", origin="lower")
    ax.set_xticks(range(len(month_year.columns)), month_year.columns, rotation=45)
    ax.set_yticks(range(12), month_year.index)
    ax.set(title="Heatmap tháng và năm", xlabel="Năm", ylabel="Tháng")
    ax.grid(False)
    fig.colorbar(image, ax=ax, label="Nghìn hành khách")
    plt.tight_layout()
    plt.show()
    """)
    code("""
    monthly_average = month_year.mean(axis=1).sort_values(ascending=False)
    display(monthly_average.rename("Trung bình nghìn hành khách").round(2).to_frame())
    """)
    markdown("""
    ## 7. Báo cáo đánh giá

    Tổng hợp kết quả từ các bảng và hình phía trên.
    """)
    code("""
    report = f'''
    ### Kết quả

    - Dữ liệu có {len(passengers)} tháng, từ {passengers.index.min():%m/%Y}
      đến {passengers.index.max():%m/%Y}.
    - ACF lag 1 là {acf_table.loc[1, "coefficient"]:.3f};
      ACF lag 12 là {acf_table.loc[12, "coefficient"]:.3f}.
    - Ljung–Box của nhiễu mô phỏng tại lag 40 có p =
      {noise_test.loc[1, "lb_pvalue"]:.3f}.
    - Ljung–Box của residual STL tại lag 12 có p =
      {residual_test.loc[0, "lb_pvalue"]:.6f}.
    - MAE forward-fill là {mae["forward_error"]:.2f} nghìn hành khách.
    - MAE nội suy là {mae["interpolation_error"]:.2f} nghìn hành khách.
    - Có {len(candidates)} ứng viên ngoại lai theo ngưỡng IQR.
    - Hai tháng có trung bình cao nhất là {int(monthly_average.index[0])}
      và {int(monthly_average.index[1])}.
    '''
    display(Markdown(report))
    """)
    markdown("""
    ### Kết luận

    Xu hướng tăng và mẫu mùa vụ theo năm tạo cơ sở để tiếp tục thử các phương
    pháp dự báo theo mùa. Residual sau STL còn dấu hiệu tự tương quan.

    Hiệu năng dự báo cần được kiểm tra trên dữ liệu ngoài mẫu theo thứ tự thời
    gian và so sánh với baseline. Bài hiện tại chưa đo sai số dự báo tương lai.
    """)
    return notebook


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute", action="store_true")
    args = parser.parse_args()
    notebook = build()
    if args.execute:
        client = NotebookClient(
            notebook,
            timeout=180,
            kernel_name="python3",
            resources={"metadata": {"path": str(ROOT)}},
        )
        client.execute()
    NOTEBOOK.parent.mkdir(parents=True, exist_ok=True)
    nb.write(notebook, NOTEBOOK)
    print(NOTEBOOK)


if __name__ == "__main__":
    main()
