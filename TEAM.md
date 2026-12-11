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
| 3 | Trần Quốc Tuấn | 2A202603561 | Core Pipeline Lead | `enforce_consistency`, `overlay.py`; chạy main + overlays; ca chữ viết tay; viết mục 4, 7 report |
| 4 | Lê Minh Phụng | TODO | Stress Test & QA Lead | `DEFENDED_SYSTEM_PROMPT`; ảnh abstention + injection; chạy stress; viết mục 3, 5, 6, 8 report; rà soát trước khi nộp |

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## NguyenTheTruong-2A202603393

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit): `src/lab25/sweep.py` (`find_sweet_spot`, commit 64f6b96); dựng endpoint Qwen3-VL-4B trên Colab T4 qua ngrok và kiểm tra `run_lab.py ping` trả `pong`; phân công vai trò trong `TEAM.md`, `group_info.json`. Chạy token sweep và chụp ảnh sweep/probe: TODO (cập nhật khi xong).
- Điều đã hiểu được: endpoint OpenAI-compatible host trên Colab dùng chung cho cả nhóm qua `VLM_BASE_URL` + `VLM_API_KEY`; `find_sweet_spot` phải chuẩn hoá giá trị chuỗi vì dòng đọc lại từ CSV là `"True"`/`"802816"`; URL ngrok đổi khi chạy lại cell cuối, API key đổi khi chạy lại cell cấu hình.
- Khó khăn và cách xử lý: pip báo xung đột `torchtune` cần `datasets` khi cài thư viện trên Colab — chỉ là cảnh báo, không ảnh hưởng lab; `run_lab.py` lỗi `UnicodeEncodeError` khi in tiếng Việt trên Windows — đặt `PYTHONUTF8=1`.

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

## LeMinhPhung-MSSV

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
