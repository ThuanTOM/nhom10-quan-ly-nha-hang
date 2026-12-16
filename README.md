# Quản lý nhà hàng – Nhóm 10

Đồ án môn **Công nghệ phần mềm**. Phần mềm quản lý nhà hàng: sơ đồ bàn, gọi món, bếp, thanh toán, báo cáo doanh thu.

| Vai trò | Nhiệm vụ chính |
|---|---|
| PM  | Lập kế hoạch sprint, quản lý backlog trên Jira, theo dõi tiến độ |
| BA  | Thu thập yêu cầu, viết user story + tiêu chí nghiệm thu, test nghiệm thu |
| DEV | Thiết kế, lập trình backend/frontend, review code, viết test |

## Công nghệ
- **Backend:** Java 21, Spring Boot, Spring Data JPA, H2 (mặc định) / MySQL
- **Frontend:** React + Vite, Material UI 9 – giao diện dựa trên mẫu [Mantis free](https://github.com/codedthemes/mantis-free-react-admin-template) (giấy phép MIT, KAN-26)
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

## Lưu dữ liệu bằng MySQL (KAN-25)
Mặc định backend chạy H2 trong bộ nhớ (tắt là mất dữ liệu, tiện để test). Muốn lưu lâu dài thì dùng MySQL 8:
1. Tạo CSDL + user (chạy một lần, cần mật khẩu root MySQL):
```powershell
& 'C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe' -u root -p -e 'source docs/database/tao_csdl_mysql.sql'
```
2. Chạy backend với profile `mysql`:
```powershell
cd backend; .\mvnw.cmd spring-boot:run "-Dspring-boot.run.profiles=mysql"
```
Bảng do Hibernate tự tạo, dữ liệu mẫu chỉ nạp khi bảng trống. Đổi máy chủ/tài khoản bằng biến môi trường `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASS`. Test tự động vẫn chạy H2, không cần MySQL.

Trên Codespaces, MySQL chạy sẵn trong container `db` (xem `.devcontainer/docker-compose.yml`) và backend tự dùng profile `mysql`; dữ liệu giữ lại khi Stop/Start Codespace (chỉ mất khi xóa Codespace).

## Chạy thử trên GitHub Codespaces (KAN-23)
Không cần cài Java/Node trên máy:
1. Trên trang repo bấm **Code → Codespaces → Create codespace on main** (tài khoản GitHub cá nhân miễn phí khoảng 60 giờ/tháng).
2. Chờ 3–5 phút lần đầu (tải thư viện); backend và frontend tự khởi động.
3. Mở tab **PORTS**, bấm địa chỉ của cổng **5173** → trang đăng nhập (tài khoản mẫu `quanly` / `123456`).
4. Muốn cho giảng viên/nhóm xem: chuột phải cổng 5173 → **Port Visibility → Public** rồi gửi link. Codespace tự tắt sau khoảng 30 phút không dùng; mở lại thì tự chạy tiếp, dữ liệu MySQL vẫn còn.
5. Khóa VNPay: vào **GitHub → Settings → Codespaces → Secrets**, thêm `VNPAY_TMN_CODE`, `VNPAY_HASH_SECRET` (chọn repo này), rồi tạo lại hoặc khởi động lại Codespace. Return URL của VNPay tự trỏ về địa chỉ Codespace.

Khởi động lại thủ công trong terminal của Codespace: `bash .devcontainer/chay-demo.sh` (log ở `/tmp/backend.log`, `/tmp/frontend.log`).

## Chatbot (KAN-21)
Nút 💬 ở góc phải màn hình, mọi vai trò dùng được. Bot hiểu câu hỏi tiếng Việt (có dấu/không dấu) về thực đơn, giá món, bàn trống, bếp, doanh thu hôm nay (chỉ Quản lý) và trả lời bằng dữ liệu thật.

Bot do nhóm tự viết theo luật (KAN-24), không gọi AI bên ngoài nên không cần API key hay chi phí: chuẩn hóa câu hỏi (bỏ dấu, chữ thường), dò từ khóa để nhận ý định rồi trả lời bằng dữ liệu thật của hệ thống. Khung chat có nút gợi ý câu hỏi theo vai trò; gõ "giúp" để xem bot trả lời được gì.

Ngoài câu hỏi dữ liệu, bot trả lời các câu cơ bản: giờ mở cửa (`nhahang.gio-mo-cua`), ngày giờ hiện tại, hình thức thanh toán, VAT, giảm giá, cách mở bàn / gọi món / xóa món / thanh toán, thao tác bếp, món rẻ nhất / đắt nhất, tổng số bàn.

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
