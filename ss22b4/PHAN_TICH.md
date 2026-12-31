# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu vào | Kết quả bình thường | Trường hợp bẫy |
|---|---|---|---|
| Xem mã | Không | Mã theo thứ tự nhập và số lượng | List rỗng vẫn in số 0 |
| Kiểm tra lô | Chuỗi mã cách nhau dấu phẩy | Không lặp hoặc vị trí lần lặp đầu tiên | Chuẩn hóa hoa thường và khoảng trắng; lô rỗng báo lỗi; mã sai làm hủy cả thao tác |
| Nhập lô | Chuỗi mã | Thêm mã mới và báo số mã bỏ | Mã trùng hệ thống hoặc lặp trong lô bị bỏ theo thứ tự gặp; lô sai không thêm mã nào |
| Tra mã | Chuỗi mã | Vị trí từ 1 hoặc báo chưa có | Mã sai báo lỗi; tra bằng từ điển, không duyệt list |
| Thoát | Lựa chọn menu | In số mã hiện có rồi kết thúc | Lựa chọn khác 1 đến 5 báo lỗi và tiếp tục |

## 2. Luồng chương trình

Khởi tạo stock theo thứ tự nhập, known từ stock và positions ánh xạ mã sang vị trí từ 1. Mỗi thao tác lô trước hết tách và chuẩn hóa toàn bộ mã; nếu có mã sai thì chưa thay đổi dữ liệu. Kiểm tra lô gọi first_duplicate. Nhập lô gọi import_batch, cập nhật known ngay khi thêm mã rồi cập nhật positions cho phần đuôi mới của stock. Tra mã gọi normalize rồi tra positions.

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

B1 Tạo từ điển rỗng lưu vị trí đầu tiên của mã.
B2 Duyệt mã theo thứ tự từ trái sang.
B3 Nếu mã đã có trong từ điển thì trả vị trí đầu tiên và vị trí hiện tại ngay.
B4 Nếu chưa có thì ghi vị trí hiện tại vào từ điển rồi tiếp tục.
B5 Hết list thì trả None.

Lưu đồ dạng chữ

Bắt đầu, tạo từ điển rỗng
Còn mã thì lấy mã kế tiếp
Mã đã có chưa
Có thì trả vị trí cũ và vị trí hiện tại
Chưa có thì ghi vị trí hiện tại rồi lặp
Hết mã thì trả không có lặp và kết thúc

| Mã thứ | Mã | Đã gặp chưa? | Từ điển sau bước |
|---:|---|---|---|
| 1 | AH000201 | Chưa | AH000201: 1 |
| 2 | AH000202 | Chưa | AH000201: 1, AH000202: 2 |
| 3 | AH000203 | Chưa | AH000201: 1, AH000202: 2, AH000203: 3 |
| 4 | AH000202 | Rồi, lần đầu ở 2 | Trả (2, 4), dừng |
| 5 | AH000201 | Chưa xét | Không chạy đến vì đã gặp lần lặp đầu |

## 4. Ba cấu trúc dữ liệu song song

`stock` giữ toàn bộ mã và thứ tự nhập để hiển thị. `known` là set cho kiểm tra mã đã có trung bình O(1). `positions` là dict cho tra mã và trả vị trí từ 1 trung bình O(1). Khi thêm mã mới, cập nhật stock rồi known, và ghi positions với chỉ số mới. Mã bị bỏ không được cập nhật cấu trúc nào.

## 5. Số phép so và Big-O

Bản cũ so mỗi mã mới với mọi mã đứng trước. Với 200000 mã không lặp, số so sánh là 200000 nhân 199999 chia 2, bằng 19999900000, thuộc O(n bình phương). Tra trong list cũng O(n) mỗi lần.

Bản mới kiểm tra lô bằng một lượt và set, trung bình O(n). Nhập lô cũng trung bình O(n), không kể chi phí tăng list amortized. Tra một mã bằng dict trung bình O(1), so với O(n) nếu tìm trong list. Bộ nhớ phụ của set cho lô là O(n); stock, known và positions chiếm O(n) theo số mã hệ thống.
