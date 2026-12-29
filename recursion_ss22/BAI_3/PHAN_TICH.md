# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Input | Output và trường hợp đặc biệt |
|---|---|---|
| 1. Xem danh mục | Không | In danh sách theo giá, mã và tổng số sản phẩm. |
| 2. Lọc theo giá | Chọn cách lọc; nhập một giá hoặc hai đầu khoảng | In các sản phẩm phù hợp và tổng số. Khoảng tính cả hai đầu; khoảng ngược báo lỗi; không có kết quả in 0 sản phẩm. Giá sai báo lỗi và menu tiếp tục. |
| 3. Gợi ý ngân sách | Giá ngân sách | In sản phẩm đắt nhất không vượt ngân sách và rẻ nhất vượt ngân sách; không có sản phẩm phù hợp thì in “không có”. Danh mục rỗng thì cả hai đều không có. |
| 4. Thêm sản phẩm | Giá, mã NK + 4 chữ số, tên 1–40 ký tự | Thêm theo thứ tự (giá, mã), in vị trí bắt đầu từ 1. Dữ liệu sai hoặc mã trùng thì báo lỗi, không thêm. |
| 5. Thoát | Chọn 5 | In số sản phẩm hiện có và kết thúc. Lựa chọn menu không hợp lệ được báo lỗi. |

## 2. Luồng chương trình

Khởi tạo danh mục đã sắp xếp và tập mã; lặp menu chính cho đến khi chọn thoát. Lựa chọn lọc mở menu phụ; mỗi giá nhập được kiểm tra và lỗi được báo mà không dừng chương trình. Các hàm nghiệp vụ trả kết quả, còn CLI chịu trách nhiệm nhập và in. Khi thêm, kiểm tra dữ liệu, tìm vị trí rồi chèn và cập nhật tập mã.

## 3. Mốc bisect và vị trí

Danh mục được sắp theo `(giá, mã)`. `bisect_left(catalog, (giá,))` trả vị trí đầu tiên có giá ít nhất bằng mốc. Bộ một phần tử `(giá,)` đứng trước mọi `(giá, mã, tên)` cùng giá vì khi phần đầu bằng nhau, tuple ngắn hơn đứng trước tuple dài hơn.

| Mốc giá | Vị trí 0-based | Ý nghĩa |
|---:|---:|---|
| 3.990.000 | 1 | Đầu nhóm giá 3.990.000 |
| 4.000.000 | 3 | Sau nhóm 3.990.000 |
| 8.990.000 | 4 | Đầu nhóm giá 8.990.000 |
| 9.000.000 | 6 | Sau nhóm 8.990.000 |

Lọc khoảng `[low, high]` lấy lát cắt từ `bisect_left(catalog, (low,))` đến `bisect_left(catalog, (high + 1,))`. Lọc dưới giá dùng mốc giá; lọc từ giá trở lên dùng cùng mốc làm đầu lát cắt. Gợi ý dùng mốc `budget + 1`: phần tử ngay trước mốc là lựa chọn vừa túi tiền nhất, phần tử tại mốc là sản phẩm rẻ nhất vượt ngân sách.

## 4. Vì sao dùng `giá đến + 1`

Mốc `high + 1` đặt sau mọi sản phẩm có giá `high`, nên lát cắt bao gồm cả đầu trên. Dùng `bisect_right(catalog, (high,))` không đúng: tuple `(high,)` ngắn hơn mọi tuple sản phẩm cùng giá, nên bisect sẽ dừng trước nhóm giá `high`, loại mất các sản phẩm ở đầu trên.

## 5. Big-O

Bisect tìm mốc mất `O(log n)`; tạo lát cắt mất thêm `O(k)` với `k` phần tử trả về. Gợi ý mất `O(log n)`. Thêm sản phẩm tìm vị trí `O(log n)`, nhưng chèn vào list cần dịch phần tử nên tổng thể `O(n)`; thêm mã vào set trung bình `O(1)`.
