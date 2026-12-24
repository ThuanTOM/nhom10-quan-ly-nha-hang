# Nhật ký thay đổi

Đánh số theo `CHÍNH.PHỤ.VÁ`: tăng CHÍNH khi thay đổi làm bản cũ không dùng được, tăng PHỤ khi thêm chức năng, tăng VÁ khi sửa lỗi.

## [1.0.1] - 2026-12-24

### Đã sửa
- Thu tiền xong, cửa sổ hóa đơn tự biến mất khi sơ đồ bàn làm mới, chưa kịp in; sau đó cửa sổ thanh toán có thể tự bật ở bàn khác.

### Thay đổi
- Báo cáo và Tổng quan ghi rõ doanh thu đã trừ giảm giá, đã gồm VAT; tiền ở Món bán chạy tính theo giá món.

## [1.0.0] - 2026-12-24

Bản phát hành đầu tiên có thẻ phiên bản.

### Chức năng
- Đăng nhập, phân quyền theo 4 vai trò (KAN-11).
- Quản lý khu vực và bàn (KAN-13), thực đơn (KAN-12, KAN-18), nhân viên (KAN-19).
- Sơ đồ bàn và gọi món (KAN-14), màn hình bếp (KAN-15).
- Thanh toán có giảm giá và VAT (KAN-16), thanh toán VNPay sandbox (KAN-22).
- Báo cáo doanh thu, món bán chạy (KAN-17), trang Tổng quan (KAN-46).
- Chatbot hỗ trợ nhân viên, tự viết theo luật (KAN-21, KAN-24).
- Lưu dữ liệu bằng MySQL (KAN-25), chạy thử trên GitHub Codespaces (KAN-23).

### Quy trình
- Dockerfile cho backend và frontend, chạy cả hệ thống bằng `docker compose`.
- Pipeline GitHub Actions: test đơn vị, test API, thử đột biến, lint, build, dựng và gọi thử bằng Docker, phát hành theo thẻ phiên bản.
- Kiểm thử API tự động và test khóa hành vi cho phần tính tiền.

### Đã sửa
- Ghi chú dài làm tràn ô trong bảng gọi món (KAN-43).
- Chữ trên nút bị viết hoa toàn bộ (KAN-44).
- Nút Xóa trong bảng gọi món bị che (KAN-46).
