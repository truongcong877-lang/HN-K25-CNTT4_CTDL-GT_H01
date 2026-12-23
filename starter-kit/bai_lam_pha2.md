# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên: Nguyễn Công Trường**
- **Lớp: CNTT4**
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini): Claude**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng: https://claude.ai/share/774fe605-4aaf-4eda-90c5-dededa55cd9b**

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [x] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
2 passed in 0.02s

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
TH1. Hàng rỗng, gọi roi_hang("BH-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có BH-111, máy đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng BH-111, BH-222, BH-333; máy cuối rời hàng, sau đó thêm BH-444
   roi_hang trả True; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm BH-444: to_list() = ['BH-111', 'BH-222', 'BH-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng BH-111, BH-222; gọi roi_hang("BH-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['BH-111', 'BH-222']; size() = 2; head is None: False; tail is None: False
```

| Trường hợp                                    | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai                                                                   |
| --------------------------------------------- | ----------------------- | ---------------------------------------------------------------------------------- |
| TH1. Hàng rỗng                                | đúng                    |                                                                                    |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng       | sai                     | `head` và `tail` đã là `None` nhưng `size()` vẫn trả 1 vì không giảm biến đếm      |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới | sai                     | `tail` lùi đúng và máy mới nối đúng, nhưng `size()` lớn hơn số máy thực tế 1 đơn v |
| TH4. Mã bảo hành không có trong hàng          | đúng                    |                                                                                    |

### b) Độ phức tạp của roi_hang

| Bước                                                   | Độ phức tạp (xấu nhất) | Lý do (một câu)                                                                    |
| ------------------------------------------------------ | ---------------------- | ---------------------------------------------------------------------------------- |
| Tìm node có giá trị value                              | O(n)                   | Phải duyệt tuần tự từ`head`, xấu nhất là đi hết n node khi mã ở cuối hoặc không có |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) | O(1)                   | Chỉ cập nhật một số cố định tham chiếu (`next`, `head`, `tail`) và biến đếm        |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, vẫn là O(n), vì bước tìm node theo giá trị vẫn phải duyệt tuần tự. Liên kết đôi chỉ giúp biết ngay node đứng trước để gỡ trong O(1), mà bản liên kết đơn đã làm được nhờ giữ biến `prev` khi duyệt(Viết 1-2 câu – xoá dòng này
