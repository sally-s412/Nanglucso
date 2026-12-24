# Năng lực số: prototype và hồ sơ thiết kế

Mở `index.html` bằng trình duyệt, không cần cài đặt hay kết nối mạng. Thanh đen trên cùng là công cụ duyệt, không thuộc sản phẩm.

- `src/`: mã nguồn. `tokens.css` lấy nguyên từ CSS của site live, tên trùng với biến trong Figma.
- `src/shop.js`: luồng mua của cá nhân và tổ chức. `src/admin.js`: phần bán hàng trong site admin. Hai phần dùng chung dữ liệu đơn hàng.
- `src/courses.json`: dữ liệu công khai của tenant, chụp ngày 23/12/2026.
- `python3 build.py`: ghép lại `index.html` sau khi sửa.

Giá, đơn hàng, suất học và tiến độ là dữ liệu mẫu. LMS chưa có thanh toán. Prototype không gọi API, không gửi email và không thu tiền.

`handoff.html` là tài liệu Design QA và bàn giao cho dev: Node ID, component, token, trạng thái còn thiếu, responsive, luồng prototype và các điểm chờ PO/BA. Dựng lại bằng `python3 src/handoff.py`.

`index.html` là bản công khai, chạy ở https://nang-luc-so.onrender.com. `noi-bo.html` có thêm hồ sơ thiết kế, chỉ dùng nội bộ. Cả hai đều do `build.py` tạo ra.
