PHÂN TÍCH VÀ THIẾT KẾ
1. Input / Output
- Chức năng 1: không nhập; in danh sách và tổng tiền. Rỗng -> báo trống.
- Chức năng 2: nhập mã, tên, quận, tiền (str); thêm vào cuối và báo đã thêm. Trống, trùng mã, tiền sai -> báo Lỗi, giữ nguyên danh sách.
- Chức năng 3: nhập mã (str); in đơn tìm thấy hoặc không thấy + số lần so sánh.
- Chức năng 4: nhập quận (str); in số đơn của quận. Trống -> báo Lỗi.
- Menu: nhập 1-5; nhập sai -> báo nhập lại.

2. Luồng chương trình
orders = make_orders()
Lặp: in menu, đọc lựa chọn:
  1 -> xem đơn | 2 -> thêm đơn | 3 -> tìm đơn | 4 -> đếm quận | 5 -> thoát | khác -> nhập lại.

3. Số lần so sánh khi tra cứu
- Ở đầu (GH1001): mẫu 1, n đơn 1 (tốt nhất).
- Ở cuối (GH1005): mẫu 5, n đơn n.
- Không có (GH9999): mẫu 5, n đơn n (xấu nhất).

4. Big-O
Chức năng 1, 2, 3, 4 đều là O(n) vì đều duyệt danh sách n đơn.
