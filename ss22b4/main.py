"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import make_stock, normalize, parse_batch, first_duplicate, import_batch, position_of


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Giữ tập known và từ điển positions song song với list stock."""
    stock = make_stock()
    known = set(stock)
    positions = {code: index for index, code in enumerate(stock, 1)}
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            match choice:
                case "1":
                    for index, code in enumerate(stock, 1):
                        print(f"{index}. {code}")
                    print(f"Có {len(stock)} mã")
                case "2":
                    codes = parse_batch(input("Các mã (cách nhau bởi dấu phẩy): "))
                    duplicate = first_duplicate(codes)
                    if duplicate is None:
                        print(f"Lô {len(codes)} mã: không có mã lặp")
                    else:
                        first, repeated = duplicate
                        print(f"Lô {len(codes)} mã: mã thứ {repeated} lặp lại mã thứ {first} ({codes[repeated - 1]})")
                case "3":
                    codes = parse_batch(input("Các mã (cách nhau bởi dấu phẩy): "))
                    old_length = len(stock)
                    added, skipped = import_batch(stock, known, codes)
                    for index in range(old_length, len(stock)):
                        positions[stock[index]] = index + 1
                    print(f"Đã nhập {added} mã, bỏ {len(skipped)} mã trùng")
                    if skipped:
                        print("Mã bị bỏ: " + ", ".join(skipped))
                case "4":
                    code = normalize(input("Mã đơn: "))
                    position = position_of(positions, code)
                    if position is None:
                        print(f"Chưa có mã {code}")
                    else:
                        print(f"Mã {code} ở vị trí {position}")
                case "5":
                    print(f"Hệ thống có {len(stock)} mã. Tạm biệt!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    import sys

    sys.stdout.reconfigure(encoding="utf-8")
    main()
