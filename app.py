PHI_DONG_GOI = 3000

mon = [
    {"ma": "M01", "ten": "Bánh mì", "gia": 15000, "con_lai": 10},
    {"ma": "M02", "ten": "Cơm gà", "gia": 35000, "con_lai": 5},
    {"ma": "M03", "ten": "Trà đá", "gia": 5000, "con_lai": 20},
]

gio_hang = {}  


def _tim_mon(ma_mon):
    for item in mon:
        if item["ma"] == ma_mon:
            return item
    return None


def them_vao_gio(ma_mon, so_luong):
    if so_luong <= 0:
        return False
    item = _tim_mon(ma_mon)
    if item is None:
        return False
    so_luong_hien_tai = gio_hang.get(ma_mon, 0)
    if so_luong_hien_tai + so_luong > item["con_lai"]:
        return False
    gio_hang[ma_mon] = so_luong_hien_tai + so_luong
    return True


def xem_gio_hang():
    if not gio_hang:
        return 0
    tong_tien = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is not None:
            thanh_tien = item["gia"] * so_luong
            tong_tien += thanh_tien
            print(f"{item['ten']} - SL: {so_luong} - Thành tiền: {thanh_tien}")
    return tong_tien


def thanh_toan(tien_khach_dua):
    if not gio_hang:
        return -1
    tong_tien_mon = 0
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is not None:
            tong_tien_mon += item["gia"] * so_luong
    tong_phai_tra = tong_tien_mon + PHI_DONG_GOI
    if tien_khach_dua < tong_phai_tra:
        return -1
    for ma_mon, so_luong in gio_hang.items():
        item = _tim_mon(ma_mon)
        if item is not None:
            item["con_lai"] -= so_luong
    gio_hang.clear()
    return tien_khach_dua - tong_phai_tra


if __name__ == "__main__":
    print("Đặt món căng tin")
    print("Thêm M01 (2):", them_vao_gio("M01", 2))
    print("Thêm M02 (1):", them_vao_gio("M02", 1))
    print("Tổng tiền món:", xem_gio_hang())
    print("Tiền thừa:", thanh_toan(80000))