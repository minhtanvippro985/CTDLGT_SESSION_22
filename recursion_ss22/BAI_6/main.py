"""Chương trình menu dòng lệnh tra bưu gửi VNPost. Chạy: python main.py"""
from buu_gui import Tracker, make_codes, check_code, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VNPOST - TRA BƯU GỬI EMS =====")
    print("1. Xem bưu gửi trong kho")
    print("2. Nhận bưu gửi")
    print("3. Phát xong bưu gửi")
    print("4. Kiểm tra hàng loạt")
    print("5. Đo so sánh list và set")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    tracker = Tracker(make_codes())

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                for index, code in enumerate(tracker.codes):
                    print("%d. %s" % (index, code))
            case "2":
                try:
                    code, index = tracker.add(input("Số hiệu: "))
                except ValueError as exc:
                    print("Lỗi: %s" % exc)
                else:
                    print("Đã nhận %s ở vị trí %d" % (code, index))
            case "3":
                try:
                    code = tracker.deliver(input("Số hiệu: "))
                except ValueError as exc:
                    print("Lỗi: %s" % exc)
                else:
                    print("Đã phát %s" % code)
            case "4":
                text = input("Số hiệu: ")
                try:
                    found, missing = tracker.batch(text)
                except ValueError as exc:
                    print("Lỗi: %s" % exc)
                else:
                    count = len(found) + len(missing)
                    print("Có %d/%d số hiệu trong kho" % (len(found), count))
                    if missing:
                        print("Không có: %s" % ", ".join(missing))
            case "5":
                print("n | list nhị phân (ms) | set (ms) | list (KB) | set (KB)")
                for size, list_ms, set_ms, list_kb, set_kb in benchmark():
                    print("%d | %.1f | %.1f | %d | %d" %
                          (size, list_ms, set_ms, list_kb, set_kb))
            case "6":
                print("Kho còn %d bưu gửi. Tạm biệt!" % len(tracker.codes))
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
