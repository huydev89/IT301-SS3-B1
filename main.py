from don_hang import make_orders, money, format_order, total_cod, find_order, add_order, count_by_district


def show_menu():
    print()
    print("===== BƯU CỤC GHTK - ĐƠN GIAO TRONG NGÀY =====")
    print("1. Xem danh sách đơn và tổng tiền thu hộ")
    print("2. Thêm đơn mới")
    print("3. Tra cứu đơn theo mã")
    print("4. Đếm đơn theo quận")
    print("5. Thoát")


def show_orders(orders):
    if not orders:
        print("Danh sách đơn đang trống.")
        return
    for i in range(len(orders)):
        print(f"{i + 1}. {format_order(orders[i])}")
    n, s = total_cod(orders)
    print(f"Tổng: {n} đơn, thu hộ {money(s)}")


def add_menu(orders):
    code = input("Nhập mã đơn: ")
    name = input("Nhập người nhận: ")
    district = input("Nhập quận: ")
    cod_text = input("Nhập tiền thu hộ: ")
    try:
        moi = add_order(orders, code, name, district, cod_text)
        print(f"Đã thêm đơn {moi[0]}. Hiện có {len(orders)} đơn.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def find_menu(orders):
    code = input("Nhập mã đơn: ")
    o, buoc = find_order(orders, code)
    if o:
        print(f"Tìm thấy: {format_order(o)} (đã so sánh {buoc} mã).")
    else:
        print(f"Không tìm thấy đơn {code.strip().upper()} (đã so sánh {buoc} mã).")


def district_menu(orders):
    q = input("Nhập tên quận: ").strip()
    if q == "":
        print("Lỗi: Quận không được để trống")
        return
    print(f"Quận {q} có {count_by_district(orders, q)} đơn.")


def main():
    orders = make_orders()
    while True:
        show_menu()
        c = input("Chọn chức năng (1-5): ").strip()
        if c == "1":
            show_orders(orders)
        elif c == "2":
            add_menu(orders)
        elif c == "3":
            find_menu(orders)
        elif c == "4":
            district_menu(orders)
        elif c == "5":
            print("Đã lưu ca làm việc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
