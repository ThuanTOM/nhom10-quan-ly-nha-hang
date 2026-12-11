# Quản lý nhà hàng – Nhóm 10

Đồ án môn **Công nghệ phần mềm**. Phần mềm quản lý nhà hàng: sơ đồ bàn, gọi món, bếp, thanh toán, báo cáo doanh thu.

| Vai trò | Nhiệm vụ chính |
|---|---|
| PM  | Lập kế hoạch sprint, quản lý backlog trên Jira, theo dõi tiến độ |
| BA  | Thu thập yêu cầu, viết user story + tiêu chí nghiệm thu, test nghiệm thu |
| DEV | Thiết kế, lập trình backend/frontend, review code, viết test |

## Công nghệ
- **Backend:** Java 21, Spring Boot, Spring Data JPA, H2 (mặc định) / MySQL
- **Frontend:** React + Vite
- **Quản lý dự án:** Jira (project `KAN`) – **Quản lý mã nguồn:** GitHub

## Cấu trúc thư mục
```
backend/    Spring Boot API (cổng 8080)
frontend/   React (cổng 5173)
docs/       Tài liệu dự án
```

## Chạy thử
```bash
# Backend
cd backend
./mvnw spring-boot:run          # Windows: mvnw.cmd spring-boot:run
# Kiểm tra: http://localhost:8080/api/health

# Frontend
cd frontend
npm install
npm run dev                     # http://localhost:5173
```

## Tài khoản mẫu (chỉ dùng khi chạy thử)
Dữ liệu mẫu được nạp tự động mỗi lần backend khởi động với H2. Mật khẩu chung: `123456`.

| Tên đăng nhập | Vai trò | Thấy các màn hình |
|---|---|---|
| `quanly` | Quản lý | Sơ đồ bàn, Bếp, Quản lý bàn, Thực đơn, Nhân viên, Báo cáo |
| `thungan` | Thu ngân | Sơ đồ bàn (thanh toán) |
| `phucvu` | Phục vụ | Sơ đồ bàn (mở bàn, gọi món) |
| `bep` | Bếp | Bếp |

API dùng token: gọi `POST /api/auth/login` để lấy `token`, sau đó gửi header `Authorization: Bearer <token>`.

## Chatbot (KAN-21)
Nút 💬 ở góc phải màn hình, mọi vai trò dùng được. Mặc định chạy chế độ **Bot**: hiểu câu hỏi tiếng Việt (có dấu/không dấu) về thực đơn, giá món, bàn trống, bếp, doanh thu hôm nay (chỉ Quản lý) và trả lời bằng dữ liệu thật.

Chế độ **AI** (tùy chọn) dùng Claude (`claude-opus-5-5`) qua SDK `anthropic-java`. Chỉ bật khi máy chạy backend có biến môi trường `ANTHROPIC_API_KEY`:
```powershell
$env:ANTHROPIC_API_KEY = "<key của nhóm>"   # không commit key lên GitHub
```
AI chỉ nhận dữ liệu đã lọc theo quyền của người hỏi; lỗi AI thì tự quay về chế độ Bot. Tắt hẳn AI: `nhahang.chatbot.ai=false`.

## Thanh toán VNPay sandbox (KAN-22)
1. Đăng ký tài khoản test tại https://sandbox.vnpayment.vn/devreg/ để nhận **mã TMN** (`vnp_TmnCode`) và **chuỗi bí mật** (`vnp_HashSecret`) qua email.
2. Đặt biến môi trường trước khi chạy backend (KHÔNG ghi vào file, KHÔNG commit):
```powershell
$env:VNPAY_TMN_CODE = "<mã TMN>"
$env:VNPAY_HASH_SECRET = "<chuỗi bí mật>"
```
3. Thu ngân chọn hình thức **VNPay (trực tuyến)** → chuyển sang trang VNPay → thanh toán bằng thẻ test (ngân hàng NCB, số thẻ `9704198526191432198`, tên `NGUYEN VAN A`, ngày phát hành `07/15`, OTP `123456`) → VNPay trả về `/vnpay-ket-qua`, máy chủ kiểm chữ ký HMAC-SHA512 + số tiền rồi mới ghi nhận hóa đơn.

Chưa đặt biến môi trường thì lựa chọn VNPay hiện "(chưa cấu hình)". IPN (`/api/vnpay/ipn`) chỉ dùng được khi backend có địa chỉ công khai; chạy localhost thì kết quả được xác nhận qua trang trả về.

## Quy ước làm việc
- Không commit thẳng lên `main`. Mỗi việc tạo một nhánh từ `develop`:
  `feature/KAN-<số>-<mo-ta-ngan>`, ví dụ `feature/KAN-5-api-mon-an`.
- Commit message bắt đầu bằng mã Jira: `KAN-5: them API danh sach mon an`.
- Xong việc thì mở Pull Request vào `develop`, cần 1 người review rồi mới merge.
