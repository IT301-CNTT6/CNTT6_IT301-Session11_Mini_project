# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT | [Sinh viên tạo link chia sẻ cuộc trò chuyện này và dán vào đây] | Rà soát SRS; hỗ trợ triển khai/kiểm thử Phần 2 và phân tích ba hàm trong `ai_thong_ke.py` |

**Lưu ý bàn giao:** Không thể tự tạo URL chia sẻ cuộc trò chuyện thay cho chủ tài khoản. Trước khi nộp, sinh viên cần tạo link chia sẻ thật trong giao diện ChatGPT và thay nội dung trong ngoặc vuông ở bảng trên. Không nộp placeholder này như một link thật.

## 2. Giữ – sửa – loại bỏ (`ai_thong_ke.py`)

Ba hàm `ai_*` gốc được giữ nguyên, không chỉnh sửa mã nguồn của chúng. Hàm `bo_phien_xong` là bản sửa riêng được viết phía dưới ba hàm gốc.

| Hàm | Quyết định | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | `[{"kwh": 10}, {"kwh": 20}, {"kwh": 5}]` → `35` | Duyệt từng phiên một lần, tổng đúng và không sửa dữ liệu đầu vào. Giả định mỗi phiên đều có khóa `kwh` hợp lệ theo cấu trúc dữ liệu của đề |
| `ai_bo_phien_xong` | Không dùng bản gốc; dùng bản sửa `bo_phien_xong` | `A:xong, B:xong, C:dang_sac` → bản gốc có thể còn sót B do xóa list trong lúc duyệt | Bản gốc vừa thay đổi list đang duyệt vừa trả về chính list đầu vào; vi phạm yêu cầu tạo list mới, không sửa đầu vào |
| `ai_dem_luot` | Giữ, chấp nhận hiệu năng O(n²) | `["A", "B", "A", "C", "B", "A"]` → `[("A", 3), ("B", 2), ("C", 1)]` | Kết quả giữ thứ tự xuất hiện đầu tiên và không dùng dict/set tra cứu nhanh theo C-03. Đổi lại, cách làm không tối ưu với dữ liệu lớn |

## 3. Một trường hợp mã AI sai và cách kiểm chứng

**Trường hợp:** Hàm `ai_bo_phien_xong` xóa phần tử khỏi danh sách trong lúc đang duyệt chính danh sách đó.

Dữ liệu kiểm chứng:

```python
ds = [
    {"bien_so": "51K-111.11", "kwh": 5, "trang_thai": "xong"},
    {"bien_so": "51K-222.22", "kwh": 7, "trang_thai": "xong"},
    {"bien_so": "51K-333.33", "kwh": 9, "trang_thai": "dang_sac"}
]
```

Khi hàm xóa phiên đầu tiên, các phần tử còn lại dịch trái một vị trí. Iterator chuyển sang chỉ số kế tiếp nên có thể bỏ qua phiên `"xong"` thứ hai. Ngoài ra, list ban đầu bị thay đổi trực tiếp.

**Cách sửa:** Hàm `bo_phien_xong` tạo list kết quả mới, duyệt `ds_phien` một lần và chỉ append phiên có `trang_thai != "xong"`. Cách này chạy O(n), giữ thứ tự và không sửa list đầu vào.

## 4. Phạm vi sử dụng AI và lưu ý về quy định AI-0

Trong quá trình làm việc với trợ lý AI ở cuộc trò chuyện này, có hỗ trợ đối với mã nguồn Phần 1 (`ctdl.py`, `lich_sac.py`) cũng như Phần 2. Tuy nhiên, SRS quy định Nhóm A (FR-01 đến FR-04) là AI-0, không dùng AI. Vì vậy, việc sử dụng hỗ trợ AI cho Nhóm A không phù hợp với quy định AI-0 của đề. Sinh viên cần đọc hiểu, tự kiểm chứng và hỏi giảng viên cách xử lý minh bạch trước khi nộp; không được ghi sai rằng Phần 1 hoàn toàn không dùng AI.
