# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên: Nguyễn Công Trường**
- **Lớp: CNTT4**
- **Link repository: https://github.com/truongcong877-lang/HN-K25-CNTT4_CTDL-GT_H01.git**
- **Hệ điều hành (Windows/macOS): Windows**
- **Phiên bản Python (gõ `python --version`):Python 3.14.5**

## 4.1. Phân tích độ phức tạp

| Hàm       | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                     |
| --------- | -------------------------------- | ------------------------------------------------------------------- |
| tim_may   | O(n)                             | hàm duyệt danh sách và so sánh với mã cần tìm                       |
| loc_trung | O(n^2)                           | hàm phải sử dụng 2 vòng lặp for để duyệt danh sách và so sánh trùng |
| goi_het   | O(n)                             | hàm duyệt hết danh sách rồi mới in ra                               |

## 4.2. Hàng máy chờ kiểm tra

> Chấm trực tiếp trên file phonedoc/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch bảo hành có nút Hoàn tác

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [x] huy_bao_hanh
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file phonedoc/lich_bao_hanh.py.

- [x] hoan_tac đẩy thao tác vào \_lam_lai
- [x] lam_lai
- [x] dat_bao_hanh, huy_bao_hanh xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file phonedoc/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
la_doi_xung("LAN2NAL")

```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

vì điều kiện là len == 1 mới dừng, khi nhập chuỗi rỗng vào test sẽ gây lỗi vì 0 != 1 nên code chạy tiếp vào trong gây lỗi
