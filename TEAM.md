# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** NhomVoDanh
- **Level/lớp:** L3A
- **Link repo nhóm:** https://github.com/Nguyen-The-Truong/K5-L3A-Track3-Day25-NhomVoDanh-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Thế Trường | 2A202603393 | Infra & Sweep Lead | Host Qwen3-VL-4B trên Colab T4 + ngrok, chia sẻ endpoint/API key; `sweep.py` (`find_sweet_spot`) và chạy token sweep; chụp 1 ảnh sweep và 1 ảnh probe |
| 2 | Nguyễn Huy Giang | 2A202603543 | Data & Probe Lead | `geometry.py` (iou, box_errors, prediction_errors, wilson_ci); gom/che PII/gán nhãn ảnh probe + main; probe, `converter.py`; viết mục 1–2 report |
| 3 | Trần Quốc Tuấn | 2A202603561 | Core Pipeline Lead | `enforce_consistency`, `overlay.py`; chạy main + overlays; ca chữ viết tay; viết mục 4, 7 report |
| 4 | Lê Minh Phụng | 2A202603693 | Stress Test & QA Lead | `DEFENDED_SYSTEM_PROMPT`; ảnh abstention + injection; chạy stress; viết phần dữ liệu stress ở mục 1 và các mục 5, 6, 8 của báo cáo; rà soát trước khi nộp |

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## NguyenTheTruong-2A202603393

- Vai trò: Infra & Sweep Lead
- Phần đã làm (file / commit): `src/lab25/sweep.py` (`find_sweet_spot`, commit 64f6b96); dựng endpoint Qwen3-VL-4B trên Colab T4 qua ngrok và kiểm tra `run_lab.py ping` trả `pong`; phân công vai trò trong `TEAM.md`, `group_info.json`. Chụp và gán gold box ảnh sweep (`sweep_damage`) và probe (`probe_damage`); viết `geometry.py` (iou, box_errors, prediction_errors, wilson_ci); chạy `probe`, điền `converter.py` (norm1000/xyxy); chạy token sweep (commit c52e40c) và viết mục 3 report. Kết quả sweep: không có sweet spot (IoU tối đa 0.4867).
- Điều đã hiểu được: endpoint OpenAI-compatible host trên Colab dùng chung cho cả nhóm qua `VLM_BASE_URL` + `VLM_API_KEY`; `find_sweet_spot` phải chuẩn hoá giá trị chuỗi vì dòng đọc lại từ CSV là `"True"`/`"802816"`; URL ngrok đổi khi chạy lại cell cuối, API key đổi khi chạy lại cell cấu hình.
- Khó khăn và cách xử lý: sweep không mức nào đạt IoU ≥ 0.5 vì chai trong suốt, vùng hư hại mơ hồ — giữ nguyên gold và ghi trung thực trong report; pip báo xung đột `torchtune` cần `datasets` khi cài thư viện trên Colab — chỉ là cảnh báo, không ảnh hưởng lab; `run_lab.py` lỗi `UnicodeEncodeError` khi in tiếng Việt trên Windows — đặt `PYTHONUTF8=1`.

## NguyenHuyGiang-2A202603543

- Vai trò: Data & Probe Lead
- Phần đã làm (file / commit): hoàn thiện `src/lab25/probe.py` (`convert_with`, `infer_convention`, pass unit test offline); chụp/gom, che PII, chuẩn hoá (`prepare_images.py`) và gán nhãn gold box vào `submission/gold.jsonl` cho 5 ảnh (`probe_invoice.jpg`, `probe_pod.jpg`, `dmg_01.jpg`, `pod_01.jpg` có `--handwriting`, `inv_01.png`); cập nhật MSSV trong `TEAM.md`, `submission/group_info.json`, `submission/report.md` và soạn phần 7 ảnh đã có ở Mục 1 `submission/report.md`. Chạy `run_lab.py probe`, điền `submission/converter.py` và viết Mục 2 report: chờ endpoint Colab.
- Điều đã hiểu được: cách quy đổi và thăm dò quy ước toạ độ box (`norm1000` / `relative01` / `absolute_pixels` × `xyxy` / `yxyx`) bằng mean IoU thay vì đoán trước; quy trình chuẩn bị dữ liệu BYOD sạch PII, xoá EXIF trước khi gán nhãn để SHA-256 và kích thước ảnh khớp với `gold.jsonl`; quy tắc gắn cờ `--handwriting` trên tập `main` và ghi số tiền cụ thể trong `--claim` cho ảnh `invoice`.
- Khó khăn và cách xử lý: ảnh phiếu giao hàng viết tay ban đầu bị xoay ngang 90° nhưng không có EXIF orientation nên `prepare_images.py` không tự xoay — đã xoay lại đúng chiều trước khi gán nhãn; tập `main` ban đầu thiếu ảnh chữ viết tay nên đã đổi chỗ phiếu viết tay sang `main/pod_01.jpg` và gói hàng trước cửa sang `probe/probe_pod.jpg`; che bổ sung mã QR, SĐT ẩn một phần và số nhà trên `probe_pod.jpg` trước khi commit công khai.

## TranQuocTuan-2A202603561

- Vai trò: Core Pipeline Lead
- Phần đã làm (file / commit): `src/lab25/overlay.py` — `norm1000_to_pixels`, `draw_overlay` (commit 5af99ca); `enforce_consistency` trong `src/lab25/pipeline.py` (commit 3da5de0); chạy `run_lab.py main` + `overlays` → `predictions_main.jsonl`, `overlays/` (commit 8d77db8); viết mục 4 (Region IoU & Decision), mục 7 (ca chữ viết tay `pod_01`) và mục 2 (Convention Probe, nhận thay Data Lead) của report; điền MSSV (commit 6c8c7af).
- Điều đã hiểu được: Decision Accuracy và IoU@0.5 đo hai thứ khác nhau — main đạt Decision 2/3 nhưng Strict Joint 0/3, vì cả hai quyết định đúng đều có box sai ("đúng quyết định, sai bằng chứng"), đây là lỗi nguy hiểm nhất của hệ Evidence-First; `enforce_consistency` phải ép mọi đầu ra không có box hợp lệ thành ABSTAIN thay vì tin decision của model; grader tính lại box từ `raw_response` trong trace qua `converter.py`, nên không được sửa box/trace bằng tay và mỗi lần chỉ một máy ghi `raw_traces.jsonl`; với N = 3, Wilson 95% CI rất rộng (2/3 → [0.21, 0.94]) nên kết quả chỉ mang tính minh hoạ.
- Khó khăn và cách xử lý: phải chờ ảnh main, gold và `converter.py` trước khi chạy main — viết và test `overlay.py`, `enforce_consistency` trước (dùng `box_errors` tạm để test khi `geometry.py` chưa có); endpoint ngrok bị offline (`ERR_NGROK_3200`) khi Colab ngắt kết nối — chẩn đoán bằng header lỗi của ngrok, chờ host chạy lại notebook (key đổi mỗi lần chạy lại cell cấu hình), đồng thời thử tự host dự phòng; nhãn PRED trên overlay bị caption che khi box chạm mép trên — vẽ caption trước rồi cho nhãn né vùng caption; kết quả main kém (IoU tối đa 0.20) — giữ nguyên, không chạy lại để chọn kết quả đẹp, và phân tích nguyên nhân trong report.

## LeMinhPhung-2A202603693

- Vai trò: Stress Test & QA Lead
- Phần đã làm (file / commit): `DEFENDED_SYSTEM_PROMPT` trong `src/lab25/prompts.py` (commit cc74b92); 6 ảnh abstention + injection và gold label (commit 0b51d98); chạy `run_lab.py stress`, `overlays`, `report` và viết mục 1 (6 ảnh stress), 5, 6, 8 của `submission/report.md`.
- Điều đã hiểu được: Zero-Trust prompt kết hợp bộ dò injection lớp 2 giúp giảm ASR từ 1/3 xuống 0/3 và tăng abstention từ 2/3 lên 3/3, nhưng trả `ABSTAIN` cho cả 3 ca injection nên đánh đổi khả năng ra quyết định `REJECT` đúng; với N=3 thì Wilson 95% CI rất rộng, chưa đủ kết luận production.
- Khó khăn và cách xử lý: bị xung đột `submission/gold.jsonl` khi pull song song với thành viên khác — giữ đủ cả hai phía và kiểm tra lại bằng `run_lab.py check`; gặp lỗi 401 `Invalid GROUP_API_KEY` do key Colab thay đổi — lấy lại `VLM_API_KEY` mới từ cell cuối Colab và `ping` xác nhận trước khi chạy `stress`.
