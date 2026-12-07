SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    return [o[:] for o in SAMPLE_ORDERS]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(o):
    return f"{o[0]} | {o[1]} | {o[2]} | {money(o[3])}"


def total_cod(orders):
    s = 0
    for o in orders:
        s += o[3]
    return len(orders), s


def find_order(orders, code):
    m = code.strip().upper()
    for i in range(len(orders)):
        if orders[i][0].upper() == m:
            return orders[i], i + 1
    return None, len(orders)


def add_order(orders, code, name, district, cod_text):
    code = code.strip().upper()
    name = name.strip()
    district = district.strip()
    s = str(cod_text).strip()

    if code == "":
        raise ValueError("Mã đơn không được để trống")
    for o in orders:
        if o[0].upper() == code:
            raise ValueError(f"Mã đơn {code} đã tồn tại")
    if name == "":
        raise ValueError("Người nhận không được để trống")
    if district == "":
        raise ValueError("Quận không được để trống")
    if not s.isdigit():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    moi = [code, name, district, int(s)]
    orders.append(moi)
    return moi


def count_by_district(orders, district):
    q = district.strip().lower()
    d = 0
    for o in orders:
        if o[2].strip().lower() == q:
            d += 1
    return d
