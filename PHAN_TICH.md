# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Hoàng Minh Nghĩa
- **Lớp:** KS25-HCM-CNTT6
- **Link repository:** https://github.com/IT301-CNTT6/CNTT6_IT301-Session11_Mini_project
- **Môi trường đo trong lần kiểm tra này:** Linux x86_64, Python 3.13.5; thông tin model CPU không được môi trường thực thi cung cấp.
- **Lưu ý:** Số đo bên dưới được chạy trong môi trường thực thi hiện tại, không phải số đo laptop cá nhân. Sinh viên cần chạy chức năng 10 trên máy của mình và thay bảng nếu giảng viên yêu cầu số đo máy cá nhân.

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai LinkedQueue, mỗi node là `Node`; giữ `head`, `tail`, `_size` | `enqueue`, `dequeue`, `peek`, `size`: O(1); duyệt kiểm tra xe trùng: O(n) | FIFO đúng với thứ tự xe đến; thêm cuối và lấy đầu không phải dịch chuyển phần tử | List: `pop(0)` O(n); deque nhanh nhưng không đáp ứng yêu cầu tự cài bằng Node |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và biến đếm `_lien_tiep` | `goi_xe`: O(1) | Chỉ cần xem đầu hàng, cập nhật biến đếm; không cần sắp xếp lại hàng | Sắp xếp toàn bộ hàng mỗi lần gọi làm tăng chi phí không cần thiết |
| Xe rời hàng chờ (FR-07) | Duyệt LinkedQueue và nối lại liên kết node | O(n) | Có thể xoá node ở đầu, giữa hoặc cuối mà vẫn cập nhật đúng `head`, `tail`, `_size` | List phải dịch chuyển phần tử; không dùng dict/set tra cứu nhanh theo C-03 |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List giữ thứ tự lịch; hai LinkedStack lưu lịch sử và lịch làm lại | Tìm/hủy: O(n); thêm cuối: O(1); push/pop stack: O(1); undo/redo thay đổi list: O(n) trong trường hợp phải tìm/chèn/xóa | Lịch cần truy cập theo vị trí và giữ thứ tự; Stack phù hợp LIFO cho thao tác gần nhất | Queue không phù hợp vì cần lấy thao tác mới nhất; chỉ dùng một stack không tách được lịch sử và thao tác chờ làm lại |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append`: O(1); duyệt hiển thị: O(5) = O(1) với giới hạn cố định | Tự loại xe cũ nhất khi thêm xe thứ sáu | List phải tự xóa phần tử đầu; deque có `maxlen` đúng mục đích |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách các bậc giá | O(b) thời gian và O(b) ngăn xếp đệ quy, với b là số bậc giá | Mỗi lời gọi xử lý một bậc, phần kWh còn lại chuyển sang bậc tiếp theo | Vòng lặp/comprehension/sum/map/reduce bị cấm trong yêu cầu FR-08 |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do |
|---|---|---|
| `LinkedQueue.enqueue` | O(1) | Nối node mới qua `tail`, không duyệt hàng |
| `LinkedQueue.dequeue` | O(1) | Lấy `head`, chuyển `head` sang node kế tiếp |
| `LinkedQueue.roi_hang` | O(n) | Có thể phải duyệt toàn bộ hàng để tìm giá trị |
| `LinkedStack.push` | O(1) | Chèn node mới vào đầu |
| `LinkedStack.pop` | O(1) | Bỏ node đầu |
| `LinkedStack.peek` | O(1) | Đọc giá trị tại `head` |
| `LinkedStack.size` | O(1) | Trả về `_size` |
| `LinkedStack.clear` | O(1) | Gán `head = None`, `_size = 0` |
| `LichSac.dat_lich` | O(n) | Kiểm tra trùng trên list trước khi append |
| `LichSac.huy_lich` | O(n) | Tìm vị trí và xóa phần tử khỏi list |
| `LichSac.hoan_tac` | O(n) | Thao tác stack O(1), nhưng hoàn tác thêm lịch phải tìm và xóa trong list |
| `LichSac.lam_lai` | O(n) | Thao tác stack O(1), nhưng có thể phải tìm/xóa/chèn trong list |
| `TramSac.xe_den` | O(n) | Kiểm tra biển số trùng bằng cách duyệt hai hàng |
| `TramSac.goi_xe` | O(1) | Chọn một hàng, dequeue đầu hàng và cập nhật bộ đếm |
| `TramSac.roi_hang` | O(n) | Tìm và bỏ node trong một trong hai hàng |

## 3. Số đo hiệu năng (FR-09)

Lệnh đo được dùng: `do_goi_het([20000, 40000, 80000])`. Mỗi cấu trúc được dựng sẵn trước khi đo; `timeit` chạy `number=1`; đơn vị là mili giây.

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 36.3 | 3.4 | 0.7
40000 | 146.7 | 5.7 | 1.3
80000 | 539.9 | 11.8 | 3.3
```

Các số đo có thể thay đổi theo CPU, hệ điều hành, phiên bản Python và tải máy. Đây là kết quả của môi trường chạy hiện tại, không đại diện cho máy cá nhân của sinh viên.

**Nhận xét:** Khi n tăng gấp đôi, `list.pop(0)` tăng khoảng 4 lần vì mỗi lần xóa đầu list phải dịch chuyển các phần tử còn lại, nên tổng chi phí gần O(n²). LinkedQueue tăng gần 2 lần vì mỗi lần dequeue là O(1), tổng thời gian O(n). deque cũng tăng gần tuyến tính và nhanh trong lần đo này do `popleft()` được tối ưu trong thư viện chuẩn. Với yêu cầu học phần, LinkedQueue là lựa chọn đáp ứng tiêu chí tự cài bằng Node; trong ứng dụng Python thực tế, deque thường là lựa chọn hiệu năng tốt nếu không có ràng buộc tự cài.

## 4. Phân tích mã do AI sinh (`ai_thong_ke.py`)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| `ai_tong_kwh` | Đúng với dữ liệu phiên có khóa `kwh` hợp lệ | O(n) thời gian, O(1) bộ nhớ phụ | Duyệt mỗi phiên đúng một lần và cộng kWh; không thay đổi danh sách đầu vào |
| `ai_bo_phien_xong` | Sai | O(n²) trong trường hợp xấu nhất do `list.remove`; có thể bỏ sót phiên | Hàm xóa phần tử khỏi chính list đang duyệt. Nếu có hai phiên `"xong"` đứng cạnh nhau, sau khi xóa phần tử đầu, iterator tiến tiếp và có thể bỏ qua phần tử kế tiếp. Hàm cũng trả lại chính list đầu vào thay vì tạo list mới |
| `ai_dem_luot` | Kết quả đúng theo thứ tự xuất hiện đầu tiên, nhưng chưa tối ưu | O(n²) thời gian, O(u) bộ nhớ phụ với u là số biển số khác nhau | Mỗi biển số kiểm tra danh sách kết quả và gọi `count` trên danh sách đầu vào. Không dùng dict/set, phù hợp giới hạn C-03 nhưng tốn thời gian bậc hai |
| `bo_phien_xong` (bản sửa) | Đúng yêu cầu FR-11 | O(n) thời gian, O(n) bộ nhớ kết quả | Tạo list mới, duyệt đầu vào đúng một lần, chỉ thêm phiên có trạng thái khác `"xong"`; giữ thứ tự và không sửa list đầu vào |

## 5. Kiểm thử

Trong thư mục `voltgo_station`, chạy:

```bash
python -m pytest -q
```

`test_cong_khai.py` là bộ test của giảng viên và được giữ nguyên. `test_cua_toi.py` bổ sung kiểm tra các trường hợp biên của FR-01 đến FR-03: hàng/ngăn xếp rỗng, lấy hết rồi thêm lại, xóa node đầu/giữa/cuối/duy nhất, giá trị trùng, lỗi đúng thông báo, hoàn tác/làm lại và thao tác mới làm mất lịch chờ làm lại.

Kết quả kiểm thử tại lần chạy trong môi trường hiện tại: **26 passed**. Cần chạy lại trên máy cá nhân trước khi nộp.
