"""Chương trình menu dòng lệnh xếp hạng cửa hàng Thế Giới Di Động. Chạy: python main.py"""
from xep_hang_cua_hang import ALLOWED, Report, make_stores, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== THẾ GIỚI DI ĐỘNG - XẾP HẠNG CỬA HÀNG =====")
    print("1. Xếp hạng theo tiêu chí")
    print("2. Xem k cửa hàng dẫn đầu")
    print("3. Cập nhật số liệu cửa hàng")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. TG02 | TP.HCM | 1250 triệu | 520 đơn | 4.4 điểm"."""
    for k, (code, province, revenue, orders, score) in enumerate(rows, 1):
        print("%d. %s | %s | %d triệu | %d đơn | %.1f điểm" % (k, code, province, revenue, orders, score))


def main():
    """Vòng lặp menu, dùng Report; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    report = Report(make_stores())
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                print("Tiêu chí: " + ", ".join(ALLOWED))
                criteria_text = input("Nhập tiêu chí, cách nhau bằng dấu phẩy: ")
                show_rows(report.rank(criteria_text))
            elif choice == "2":
                criteria_text = input("Nhập tiêu chí, cách nhau bằng dấu phẩy: ")
                k_text = input("Số cửa hàng: ")
                show_rows(report.top(criteria_text, k_text))
            elif choice == "3":
                code = input("Mã cửa hàng: ")
                revenue_text = input("Doanh thu mới (triệu đồng): ")
                orders_text = input("Số đơn mới: ")
                updated_code = report.update(code, revenue_text, orders_text)
                print(f"Đã cập nhật {updated_code}")
            elif choice == "4":
                print("n | bản cũ (ms) | bản mới (ms)")
                for n, old_ms, new_ms in benchmark():
                    print(f"{n} | {old_ms:.1f} | {new_ms:.1f}")
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print("Lỗi:", error)


if __name__ == "__main__":
    main()
