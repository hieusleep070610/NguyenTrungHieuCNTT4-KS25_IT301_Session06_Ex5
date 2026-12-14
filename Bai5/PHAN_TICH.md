# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|1 |Số giao dịch |In k giao dịch mới nhất trước |Số giao dịch không số nguyên |
|2 |Nội dung,số tiền |Tạo mã tự động, thêm giao dịch vào cuối list |Nội dung trống, tiền sai |
|3 |số phần tử |In các mốc số phần tử và dung lượng list |n != 1-100 |
|4 |Không |In thời gian chạy của hai thuật toán với n = 20.000, 40.000, 80.000 |Không |
|5 |Lựa chọn |Kết thúc chương trình | Lỗi: Vui lòng chọn chức năng từ 1 đến 5|

## 2. Luồng chương trình

Chức năng 1 – Xem sao kê gần nhất
- Nhập số lượng giao dịch k.
- Kiểm tra dữ liệu nhập hợp lệ.
- Duyệt danh sách từ cuối về đầu.
- Sử dụng append() để tạo danh sách sao kê mới.
- In ra k giao dịch mới nhất.
- Quay lại menu chính.
Chức năng 2 – Ghi giao dịch
- Nhập nội dung giao dịch.
- Nhập số tiền giao dịch.
- Kiểm tra nội dung không được để trống.
- Kiểm tra số tiền phải là số nguyên khác 0.
- Tạo mã giao dịch tự động.
- Sử dụng append() thêm giao dịch vào cuối danh sách.
- Thông báo kết quả.
- Quay lại menu chính.
Chức năng 3 – Quan sát dung lượng list
- Nhập số phần tử n từ 1 đến 100.
- Kiểm tra dữ liệu nhập hợp lệ.
- Tạo một list rỗng.
- Ghi nhận dung lượng ban đầu bằng sys.getsizeof().
- Thêm lần lượt từng phần tử bằng append().
- Kiểm tra dung lượng sau mỗi lần thêm.
- Lưu lại các mốc khi dung lượng thay đổi.
- In bảng kết quả.
- Quay lại menu chính.
Chức năng 4 – Đo hiệu năng
- Tạo dữ liệu giao dịch với 20.000, 40.000 và 80.000 phần tử.
- Đo thời gian thực hiện của statement_slow.
- Đo thời gian thực hiện của latest_first.
- So sánh thời gian chạy của hai thuật toán.
- In bảng kết quả.
- Quay lại menu chính.
Chức năng 5 – Thoát

- Kết thúc chương trình.

## 3. insert(0) và đọc từ cuối

Phiên bản Python, máy đo:

| n | insert(0) (ms) | Đọc từ cuối (ms) |
|---|---|---|
| 20.000 |66.9	|1.25 |
| 40.000 |266.9	|2.67 |
| 80.000 |1080.5|5.08 |

## 4. Mốc dung lượng list (n = 40)

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---|---|---|
|0 |40|0 |
|1 |56 |+16 |
|3 |56 |0 |
|5 |72 |+16 |
|7 |72 |0 |


Vì sao append tính trung bình vẫn nhanh:
Vì độ phức tạp của append là O(1)