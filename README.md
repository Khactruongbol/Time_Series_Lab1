# Time Series Learning Lab

Repo học và thực hành phân tích chuỗi thời gian theo tháng.

## Notebook chính

**[Lab 1 — Khám phá chuỗi thời gian](notebooks/lab_01_exploration.ipynb)**

Notebook chứa lý thuyết, mã tính trực tiếp, bảng, biểu đồ và kết luận.
Các ô đã được chạy và lưu output. Có thể đọc kết quả ngay khi mở file.

## Mở notebook

Cài môi trường theo hướng dẫn bên dưới. Sau đó cài các gói notebook.

~~~powershell
uv pip install --python .venv/Scripts/python.exe -e ".[notebook,test]"
& .venv/Scripts/python.exe -m jupyterlab notebooks/lab_01_exploration.ipynb
~~~

Để chạy lại toàn bộ, chọn Run All trong JupyterLab.

Script tạo notebook nằm tại tools/build_notebook.py. Lệnh sau dựng lại và
thực thi notebook, ghi đè file notebook hiện tại.

~~~powershell
& .venv/Scripts/python.exe tools/build_notebook.py --execute
~~~

## Kết quả học tập

Sau bài này, người học có thể đọc một chuỗi theo thời gian, kiểm tra cấu trúc tương quan, thực hiện phân rã, đánh giá dữ liệu thiếu và trình bày kết luận có bằng chứng.

## Bắt đầu

1. Đọc [bài học](docs/LESSON.md) để hiểu từng khái niệm và bài tập.
2. Xem [kế hoạch](docs/PLAN.md) và [quy tắc](docs/RULES.md).
3. Theo [quy trình](docs/WORKFLOW.md) để thực hiện.
4. Dùng [hướng dẫn agent](agent/START.md) nếu giao bài cho agent.

## Cài đặt

Cần Python 3.11 trở lên và Git. Ví dụ PowerShell tại thư mục repo.

~~~powershell
python -m venv .venv
& .venv/Scripts/python.exe -m pip install -e ".[test]"
~~~

Nếu có uv và muốn dùng Python 3.12.

~~~powershell
uv venv --python 3.12 .venv
uv pip install --python .venv/Scripts/python.exe -e ".[test]"
~~~

Chọn một cách cài đặt phù hợp với môi trường.

Để dùng phiên bản đã khóa cho Python 3.12 trên Windows, có thể cài theo lệnh sau sau khi tạo .venv bằng uv.

~~~powershell
uv pip sync --python .venv/Scripts/python.exe requirements.lock.txt
uv pip install --python .venv/Scripts/python.exe --no-deps -e .
~~~

## Kiểm tra

~~~powershell
& .venv/Scripts/python.exe -m pytest -q
~~~

## Chạy bài

~~~powershell
& .venv/Scripts/python.exe -m tslab --output outputs/run_01
~~~

Thư mục kết quả phải rỗng hoặc chưa tồn tại. Đặt tên mới cho mỗi lần chạy.

## Chạy từng chặng

Chọn một đường dẫn mới và dùng cùng đường dẫn cho mọi chặng.

~~~powershell
& .venv/Scripts/python.exe -m tslab.stage 0 --run outputs/training_01
& .venv/Scripts/python.exe -m tslab.stage 1 --run outputs/training_01
& .venv/Scripts/python.exe -m tslab.stage 2 --run outputs/training_01
& .venv/Scripts/python.exe -m tslab.stage 3 --run outputs/training_01
& .venv/Scripts/python.exe -m tslab.stage 4 --run outputs/training_01
& .venv/Scripts/python.exe -m tslab.stage 5 --run outputs/training_01
~~~

Kiểm tra complete.json và kết quả sau mỗi lệnh. E6 là bước viết báo cáo theo agent/E6.md.

## Đọc kết quả

- Các bảng CSV chứa số liệu trung gian.
- Các hình PNG trình bày chuỗi và kết quả phân tích.
- summary.json chứa các chỉ số tổng hợp.
- [Báo cáo mẫu](docs/REPORT.md) ghi nhận kết quả của lần kiểm chứng.
- [Lần chạy minh họa](examples/run_01/) chứa bảng và hình của từng chặng.

## Cấu trúc

~~~text
data/                 Dữ liệu và thông tin kiểm chứng
src/tslab/data.py     Đọc và kiểm tra dữ liệu
src/tslab/analysis.py Các phép phân tích
src/tslab/plots.py    Biểu đồ
src/tslab/run.py      Điều phối bài thực hành
src/tslab/stage.py    Chạy từng chặng
tests/                Kiểm thử
docs/                 Bài học và tài liệu thực hiện
notebooks/            Bài thực hành đã chạy
tools/                Script tạo notebook
agent/                Hướng dẫn thực thi cho agent
outputs/              Kết quả từng lần chạy
~~~

## Phạm vi

Bài tập dừng ở khám phá và chẩn đoán dữ liệu. Việc đánh giá hiệu năng dự báo cần một bài thực hành riêng với tập kiểm tra theo thời gian.
