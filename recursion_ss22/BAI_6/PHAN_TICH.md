# Phân tích: tra bưu gửi VNPost

## Input / Output và luồng

Khởi tạo `Tracker` với list đã sắp xếp và set cùng nội dung; lặp menu đến khi chọn 6. Mỗi thao tác kiểm tra/chuẩn hóa mã trước khi thay đổi kho; lỗi được báo và quay lại menu.

| Chức năng | Input | Kết quả / trường hợp lỗi |
|---|---|---|
| 1. Xem kho | Không | In mã theo thứ tự, vị trí từ 0. |
| 2. Nhận | Một mã | Thêm vào list đúng vị trí và set; mã trùng hoặc sai định dạng báo lỗi, không đổi kho. |
| 3. Phát | Một mã | Xóa khỏi cả hai cấu trúc; mã không có hoặc sai định dạng báo lỗi. |
| 4. Tra hàng loạt | Mã cách nhau bằng dấu phẩy/khoảng trắng | In số mã có trên tổng số và danh sách mã thiếu theo thứ tự nhập. Không nhập mã hoặc có mã sai định dạng thì báo lỗi. |
| 5. Đo | Không | So sánh thời gian tra và kích thước list/set ở ba quy mô. |
| 6. Thoát | Chọn 6 | In số bưu gửi còn lại; lựa chọn khác 1–6 báo lỗi. |

## `has_list` và `deliver`

`has_list` chuẩn hóa mã, tìm vị trí bằng `bisect_left`, rồi chỉ trả về có nếu vị trí còn trong list và phần tử tại đó bằng mã cần tìm. Vì vậy vị trí chèn không bị nhầm là kết quả tìm thấy.

- Với `EE100200315VN`, `bisect_left` trả vị trí 1; phần tử tại vị trí đó bằng mã. `deliver` xóa phần tử 1 và bỏ mã khỏi set.
- Với `EE999999999VN`, vị trí tìm được là `len(codes)`; kiểm tra biên trước khi truy cập nên báo `Không có số hiệu: EE999999999VN`, không làm đổi kho.

## Đo và độ phức tạp

Đo bằng Python 3.14.5 trên Windows 10; 20.000 truy vấn, thời gian trung bình mỗi lượt đo. `sys.getsizeof` đo phần chứa của list/set, không cộng kích thước chuỗi mã dùng chung.

| Số mã | List nhị phân (ms) | Set (ms) | List (KB) | Set (KB) |
|---:|---:|---:|---:|---:|
| 100.000 | 14.5 | 3.7 | 782 | 4.096 |
| 200.000 | 17.4 | 4.9 | 1.586 | 8.192 |
| 400.000 | 20.5 | 4.8 | 3.215 | 16.384 |

Tra list `O(log n)`; tra set trung bình `O(1)`. Nhận và phát trên list mất `O(n)` do chèn/xóa cần dịch phần tử; cập nhật set trung bình `O(1)`. List phù hợp khi cần giữ thứ tự, in danh sách hoặc tìm phần tử kế tiếp; set phù hợp khi ưu tiên tra cứu nhanh. Với bưu cục cần cả thứ tự lẫn tra nhanh, giữ đồng bộ hai cấu trúc như thiết kế.
