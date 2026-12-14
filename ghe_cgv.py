
"""Nghiệp vụ sơ đồ ghế một phòng chiếu CGV Vincom Bà Triệu.

Phòng chiếu là list các hàng; mỗi hàng là list các ô "." (trống) hoặc "X" (đã đặt). Hàng đặt tên A, B, C...; ghế đánh số từ 1.
"""

BOOKED = ["A3", "A4", "C5", "C6", "C7", "E1"]


def make_hall(rows, cols):
    """Phòng chiếu rows hàng, cols ghế mỗi hàng, mọi ghế trống; mỗi hàng là một list riêng.
    rows từ 1 đến 26, cols từ 1 đến 30, sai báo ValueError("Kích thước phòng không hợp lệ")."""
    if not isinstance(rows, int) or not isinstance(cols, int):
        raise ValueError("Kích thước phòng không hợp lệ")
    if rows < 1 or rows > 26 or cols < 1 or cols > 30:
        raise ValueError("Kích thước phòng không hợp lệ")
    hall = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(".")
        hall.append(row)
    return hall


def make_sample_hall():
    """Có sẵn. Phòng 5 hàng x 10 ghế với các ghế trong BOOKED đã đặt."""
    hall = make_hall(5, 10)
    for seat in BOOKED:
        book(hall, seat)
    return hall


def render(hall):
    """Có sẵn. Chuỗi nhiều dòng vẽ sơ đồ, ví dụ "A  . . X X . . . . . .", dòng cuối là màn hình."""
    lines = [f"{chr(65 + r)}  " + " ".join(row) for r, row in enumerate(hall)]
    return "\n".join(lines + ["   " + "MÀN HÌNH".center(2 * len(hall[0]) - 1, "=")])


def parse_seat(hall, text):
    """Đổi "C5" (chữ thường được) thành bộ (chỉ số hàng, chỉ số ghế) tính từ 0. Sai dạng (một chữ cái rồi số nguyên)
    báo ValueError("Ghế không hợp lệ"); hàng hoặc số ghế ngoài phòng báo ValueError("Ghế ngoài phòng chiếu")."""
    text = str(text).strip().upper()
    if len(text) < 2:
        raise ValueError("Ghế không hợp lệ")
    if not text[0].isalpha() or len(text[0]) != 1 or not text[1:].isdigit():
        raise ValueError("Ghế không hợp lệ")
    row = ord(text[0]) - 65
    col = int(text[1:]) - 1
    if row < 0 or row >= len(hall) or col < 0 or col >= len(hall[0]):
        raise ValueError("Ghế ngoài phòng chiếu")
    return row, col


def book(hall, text):
    """Đặt ghế; ghế đã đặt báo ValueError("Ghế <GHẾ> đã có người đặt"). Trả về tên ghế chuẩn ("C5")."""
    row, col = parse_seat(hall, text)
    seat = chr(row + 65) + str(col + 1)
    if hall[row][col] == "X":
        raise ValueError(f"Ghế {seat} đã có người đặt")
    hall[row][col] = "X"
    return seat


def cancel(hall, text):
    """Hủy đặt ghế; ghế đang trống báo ValueError("Ghế <GHẾ> chưa được đặt"). Trả về tên ghế chuẩn."""
    row, col = parse_seat(hall, text)
    seat = chr(row + 65) + str(col + 1)
    if hall[row][col] == ".":
        raise ValueError(f"Ghế {seat} chưa được đặt")
    hall[row][col] = "."
    return seat


def free_count(hall):
    """(số ghế trống, tổng số ghế)."""
    available = 0
    total = 0
    for row in hall:
        for seat in row:
            total += 1
            if seat == ".":
                available += 1
    return available, total


def find_block(hall, k):
    """Tên ghế đầu và ghế cuối của k ghế trống liền nhau đầu tiên (xét hàng A trước, trong hàng từ trái sang phải),
    ví dụ ("A5", "A7"); không có trả None. Mỗi hàng duyệt một lượt."""
    if isinstance(k, str):
        k = k.strip()
        if k.isdigit():
            k = int(k)
    if not isinstance(k, int) or isinstance(k, bool) or k < 1 or k > 10:
        raise ValueError("Số người phải là số nguyên từ 1 đến 10")
    for r in range(len(hall)):
        count = 0
        start = 0
        for c in range(len(hall[r])):
            if hall[r][c] == ".":
                if count == 0:
                    start = c
                count += 1
                if count == k:
                    first = chr(r + 65) + str(start + 1)
                    last = chr(r + 65) + str(c + 1)
                    return first, last
            else:
                count = 0
    return None