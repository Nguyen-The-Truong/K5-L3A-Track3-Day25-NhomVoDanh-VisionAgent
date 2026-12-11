# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** NhomVoDanh
- **Level/lớp:** L3A
- **Link repo nhóm:** TODO

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Thế Trường | 2A202603393 | Infra & Sweep Lead | Host Qwen3-VL-4B trên Colab T4 + ngrok, chia sẻ endpoint/API key; `sweep.py` (`find_sweet_spot`) và chạy token sweep; chụp 1 ảnh sweep và 1 ảnh probe |
| 2 | Nguyễn Huy Giang | TODO | Data & Probe Lead | `geometry.py` (iou, box_errors, prediction_errors, wilson_ci); gom/che PII/gán nhãn ảnh probe + main; probe, `converter.py`; viết mục 1–2 report |
| 3 | Trần Quốc Tuấn | TODO | Core Pipeline Lead | `enforce_consistency`, `overlay.py`; chạy main + overlays; ca chữ viết tay; viết mục 4, 7 report |
| 4 | Lê Minh Phúc | TODO | Stress Test & QA Lead | `DEFENDED_SYSTEM_PROMPT`; ảnh abstention + injection; chạy stress; viết mục 3, 5, 6, 8 report; rà soát trước khi nộp |

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## NguyenTheTruong-2A202603393

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## NguyenHuyGiang-MSSV

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## TranQuocTuan-MSSV

- Vai trò: Core Pipeline Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:

## LeMinhPhuc-MSSV

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
