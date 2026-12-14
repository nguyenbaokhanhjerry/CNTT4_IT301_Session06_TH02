"""Chương trình menu dòng lệnh sơ đồ ghế CGV. Chạy: python main.py"""
from ghe_cgv import make_sample_hall, render, book, cancel, free_count, find_block


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CGV VINCOM BÀ TRIỆU - PHÒNG 3 =====")
    print("1. Xem sơ đồ ghế")
    print("2. Đặt ghế")
    print("3. Hủy ghế")
    print("4. Tìm ghế ngồi cùng nhau")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    hall = make_sample_hall()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                print(render(hall))
                available, total = free_count(hall)
                print(f"Còn trống {available}/{total} ghế")
            case "2":
                seat_text = input("Nhập ghế muốn đặt: ")
                try:
                    seat = book(hall, seat_text)
                    print(f"Đã đặt ghế {seat}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                seat_text = input("Nhập ghế muốn hủy: ")
                try:
                    seat = cancel(hall, seat_text)
                    print(f"Đã hủy ghế {seat}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                people_text = input("Nhập số người: ")
                try:
                    people = int(people_text)
                    block = find_block(hall, people)
                    if block is None:
                        print("Không còn đủ ghế liền nhau.")
                    else:
                        print(f"Gợi ý: {block[0]} đến {block[1]}")
                except ValueError:
                    print("Lỗi: Số người phải là số nguyên từ 1 đến 10")
            case "5":
                print("Đã thoát chương trình.")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()