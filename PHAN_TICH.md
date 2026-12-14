# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu)                          | Kết quả in ra khi hợp lệ                                 | Thông báo trong các bẫy                                                                                                                                                       |
| ----------- | ------------------------------------------------ | ------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1           | Không cần nhập                                | In sơ đồ từng hàng; in Còn trống <a></a>/<n></n> ghế | Không có                                                                                                                                                                        |
| 2           | Tên ghế, ví dụ C5; chấp nhận chữ thường | Đổi ô thành "X"; in Đã đặt ghế C5                   | Sai dạng như 5B, CC5, rỗng: Lỗi: Ghế không hợp lệ; ngoài phòng như F1, A11, A0: Lỗi: Ghế ngoài phòng chiếu; ghế đã đặt: Lỗi: Ghế C5 đã có người đặt |
| 3           | Tên ghế, ví dụ C5                            | Đổi ô thành "."; in Đã hủy ghế C5.                   | Sai dạng / ngoài phòng giống chức năng đặt; ghế đang trống: Lỗi: Ghế C5 chưa được đặt                                                                          |
| 4           | Số người k từ 1 đến 10                     | In Gợi ý: A5 đến A7 theo khối trống đầu tiên        | Không phải số nguyên hoặc ngoài 1–10: Lỗi: Số người phải là số nguyên từ 1 đến 10; không có khối phù hợp: Không còn đủ ghế liền nhau                 |
| menu        | Lựa chọn từ 1 đến 5                         | Chạy chức năng tương ứng                               | Lựa chọn khác: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5                                                                                                   |

## 2. Luồng chương trình

1. Tạo phòng bằng make_sample_hall()
2. In menu và nhận lựa chọn
3. Nếu chọn 1, gọi render() và free_count() rồi in sơ đồ và số ghế trống
4. Nếu chọn 2 hoặc 3, nhận tên ghế, gọi book() hoặc cancel(). Nếu hàm báo ValueError, in Lỗi: ... và tiếp tục vòng lặp
5. Nếu chọn 4, nhận số người, chuyển sang số nguyên rồi gọi find_block(). Nếu không chuyển được hoặc số người không hợp lệ, in thông báo lỗi. Nếu hàm trả về None, báo không đủ ghế; ngược lại in ghế đầu và cuối
6. Nếu chọn 5, kết thúc chương trình. Nếu lựa chọn menu sai, in thông báo và tiếp tục
7. Sau mỗi thao tác chưa thoát, in [menu chính] rồi nhận lựa chọn tiếp theo

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

hall -----> hàng 0 --

| |-----> [".", ".", "."]

          -----> hàng 1  --

## 4. Công thức chỉ số và Big-O

| Thao tác         | Big-O theo R, C | Lý do                                                                                    |
| ----------------- | --------------- | ----------------------------------------------------------------------------------------- |
| Tạo phòng       | O(R × C)       | Tạo R list hàng, mỗi hàng có C ô                                                    |
| Đặt ghế        | O(1)            | Phân tích tên ghế và truy cập/cập nhật một ô theo chỉ số                      |
| Hủy ghế         | O(1)            | Tương tự đặt ghế, chỉ cập nhật một ô                                           |
| Đếm ghế trống | O(R × C)       | Duyệt tất cả ô để đếm "."                                                         |
| Tìm khối k ghế | O(R × C)       | Mỗi hàng duyệt từ trái sang phải đúng một lượt, tổng cộng tối đa R × C ô |
