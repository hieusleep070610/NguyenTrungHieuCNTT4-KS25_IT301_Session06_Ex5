"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def parse_nonnegative(text, maximum):
    """Đọc số nguyên không âm; chặn giá trị lớn để tránh chuyển đổi số quá dài."""
    if not text or not text.isascii() or not text.isdigit():
        return None
    value = 0
    for digit in text:
        value = min(maximum + 1, value * 10 + ord(digit) - ord("0"))
    return value


def show_menu():
    """Có sẵn. In menu chính."""
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "5":
                print("Cảm ơn quý khách đã sử dụng MB Bank!")
                return
            case "1" | "2" | "3" | "4":
                pass
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
                print()
                continue

        match choice:
            case "1":
                count_text = input("Số giao dịch: ").strip()
                count = parse_nonnegative(count_text, len(txs))
                if count is None:
                    print("Lỗi: Số giao dịch phải là số nguyên không âm")
                else:
                    for tx in latest_first(txs, count):
                        print(f"{tx[0]} | {tx[1]} | {money(tx[2])}")
            case "2":
                content = input("Nội dung: ")
                amount_text = input("Số tiền (âm là tiền ra): ")
                clean_amount = amount_text.strip()
                digits = clean_amount[1:] if clean_amount[:1] in ("+", "-") else clean_amount
                valid_amount = (
                    bool(digits)
                    and digits.isascii()
                    and digits.isdigit()
                    and any(digit != "0" for digit in digits)
                )
                if not content.strip():
                    print("Lỗi: Nội dung không được để trống")
                elif not valid_amount:
                    print("Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)")
                else:
                    tx = add_tx(txs, content, amount_text)
                    print(f"Đã ghi {tx[0]}: {money(tx[2])}.")
            case "3":
                count_text = input("Số phần tử: ").strip()
                count = parse_nonnegative(count_text, 100)
                if count is None or not 1 <= count <= 100:
                    print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
                else:
                    print("số phần tử | getsizeof (byte)")
                    for item_count, size in capacity_steps(count):
                        print(f"{item_count} | {size}")
            case "4":
                print("n | insert(0) (ms) | đọc từ cuối (ms)")
                for size, slow_ms, latest_ms in benchmark(SIZES):
                    print(f"{size} | {slow_ms:.2f} | {latest_ms:.2f}")
        print()


if __name__ == "__main__":
    main()
