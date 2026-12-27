# Quản lý nhà hàng – Nhóm 10

[![CI](https://github.com/ThuanTOM/nhom10-quan-ly-nha-hang/actions/workflows/ci.yml/badge.svg?branch=develop)](https://github.com/ThuanTOM/nhom10-quan-ly-nha-hang/actions/workflows/ci.yml)

Đồ án môn **Công nghệ phần mềm**. Phần mềm quản lý nhà hàng: sơ đồ bàn, gọi món, màn hình bếp, thanh toán (tiền mặt / chuyển khoản / thẻ / VNPay), báo cáo doanh thu, quản lý thực đơn – bàn – nhân viên, chatbot hỗ trợ.

## Tài liệu nộp

| Tài liệu | File |
|---|---|
| Báo cáo (xem ngay trên web) | [PDF](docs/bao-cao/Nhom10-BaoCao-QuanLyNhaHang.pdf) |
| Báo cáo (tải về) | [Word](docs/bao-cao/Nhom10-BaoCao-QuanLyNhaHang.docx) |
| Slide thuyết trình (tải về) | [PowerPoint](docs/bao-cao/Nhom10-ThuyetTrinh-QuanLyNhaHang.pptx) |

## Mục lục
1. [Công nghệ](#công-nghệ)
2. [Cách nhanh nhất: chạy trên GitHub Codespaces](#cách-1-chạy-trên-github-codespaces-không-cần-cài-gì)
3. [Chạy trên máy cá nhân](#cách-2-chạy-trên-máy-cá-nhân)
4. [Lưu dữ liệu bằng MySQL](#cách-3-lưu-dữ-liệu-lâu-dài-bằng-mysql)
5. [Chạy bằng Docker](#cách-4-chạy-bằng-docker)
6. [Tài khoản mẫu](#tài-khoản-mẫu)
7. [Bật thanh toán VNPay sandbox](#bật-thanh-toán-vnpay-sandbox)
8. [Chạy test và build](#chạy-test-và-build)
9. [Xử lý lỗi thường gặp](#xử-lý-lỗi-thường-gặp)
10. [Chức năng chính](#chức-năng-chính)
11. [Quy ước làm việc](#quy-ước-làm-việc)

## Công nghệ

| Phần | Công nghệ |
|---|---|
| Backend | Java 21, Spring Boot 4, Spring Data JPA, H2 (mặc định) / MySQL 8 |
| Frontend | React 18 + Vite, Material UI 9 – giao diện dựa trên mẫu [Mantis free](https://github.com/codedthemes/mantis-free-react-admin-template) (giấy phép MIT) |
| Quản lý dự án | Jira (project `KAN`), GitHub (nhánh `main` / `develop` / `feature/*`) |

```
backend/        Spring Boot API – cổng 8080
frontend/       React – cổng 5173 (tự chuyển /api/* sang backend)
docs/database/  Script tạo CSDL MySQL
docs/ai/        Khai báo sử dụng AI
.devcontainer/  Cấu hình GitHub Codespaces (Java + Node + MySQL)
.github/        Pipeline CI/CD (GitHub Actions)
```

---

## Cách 1: Chạy trên GitHub Codespaces (không cần cài gì)

Phù hợp để giảng viên hoặc thành viên mới xem thử. Cần tài khoản GitHub (gói miễn phí có khoảng 60 giờ/tháng).

1. Vào trang repo → bấm nút xanh **Code** → tab **Codespaces** → **Create codespace on main**.
2. Chờ lần đầu khoảng **3–5 phút**: Codespace tự cài Java 21, Node 20, MySQL 8, tải thư viện, rồi tự bật backend và frontend.
3. Mở tab **PORTS** (cạnh tab Terminal) → bấm vào địa chỉ của cổng **5173 (Frontend)** → hiện trang đăng nhập.
4. Đăng nhập bằng [tài khoản mẫu](#tài-khoản-mẫu), ví dụ `quanly` / `123456`.

Lưu ý:
- Mở trang mà thấy **HTTP ERROR 502** nghĩa là ứng dụng chưa khởi động xong → chờ 1 phút rồi bấm Reload. Vẫn lỗi thì xem [mục xử lý lỗi](#codespaces-báo-http-error-502).
- Muốn gửi link cho người khác xem: chuột phải cổng 5173 → **Port Visibility → Public**.
- Codespace tự tắt sau khoảng 30 phút không dùng. Mở lại thì ứng dụng tự chạy, **dữ liệu MySQL vẫn còn** (chỉ mất khi xóa Codespace).
- Sau khi `git pull` code mới, chạy lại trong Terminal của Codespace:
  ```bash
  cd frontend && npm ci && cd ..
  bash .devcontainer/chay-demo.sh
  ```
  Log nằm ở `/tmp/backend.log` và `/tmp/frontend.log`.

---

## Cách 2: Chạy trên máy cá nhân

### Bước 1 – Cài phần mềm (một lần)

| Phần mềm | Phiên bản | Kiểm tra đã cài chưa |
|---|---|---|
| [Git](https://git-scm.com/downloads) | bất kỳ | `git --version` |
| [JDK](https://adoptium.net/) | **21** | `java -version` (phải ra `21.x`) |
| [Node.js](https://nodejs.org/) | **20 LTS** trở lên | `node -v` |
| MySQL 8 | *không bắt buộc* – chỉ cần cho [Cách 3](#cách-3-lưu-dữ-liệu-lâu-dài-bằng-mysql) | |

Không cần cài Maven: dự án có sẵn Maven Wrapper (`mvnw` / `mvnw.cmd`).

### Bước 2 – Tải mã nguồn

```powershell
git clone https://github.com/ThuanTOM/nhom10-quan-ly-nha-hang.git
```
```powershell
cd nhom10-quan-ly-nha-hang
```

### Bước 3 – Chạy backend (cửa sổ terminal thứ nhất)

Windows (PowerShell):
```powershell
cd backend
```
```powershell
.\mvnw.cmd spring-boot:run
```

macOS / Linux:
```bash
cd backend && ./mvnw spring-boot:run
```

Lần đầu Maven tải thư viện mất vài phút. Chạy xong khi thấy dòng `Started BackendApplication`. Kiểm tra bằng trình duyệt: http://localhost:8080/api/health → `{"status":"UP",...}`.

Mặc định backend dùng **H2 trong bộ nhớ**: không cần cài CSDL, dữ liệu mẫu tự nạp, nhưng **tắt backend là mất dữ liệu** đã nhập. Muốn giữ dữ liệu thì dùng [MySQL](#cách-3-lưu-dữ-liệu-lâu-dài-bằng-mysql).

### Bước 4 – Chạy frontend (cửa sổ terminal thứ hai)

```powershell
cd frontend
```
```powershell
npm install
```
```powershell
npm run dev
```

Mở http://localhost:5173 → trang đăng nhập. Để nguyên cả hai cửa sổ terminal trong lúc dùng; tắt bằng `Ctrl + C`.

Lần sau chỉ cần chạy lại Bước 3 và `npm run dev` ở Bước 4. Sau mỗi lần `git pull` thì chạy lại `npm install` (phòng khi có thư viện mới).

---

## Cách 3: Lưu dữ liệu lâu dài bằng MySQL

1. Cài MySQL 8 (Windows: [MySQL Installer](https://dev.mysql.com/downloads/installer/)), nhớ mật khẩu `root`.
2. Tạo CSDL `quanlynhahang` và user `nhahang` (chạy **một lần**, ở thư mục gốc repo; nhập mật khẩu root khi được hỏi):

   Windows (PowerShell):
   ```powershell
   & 'C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe' -u root -p -e 'source docs/database/tao_csdl_mysql.sql'
   ```
   macOS / Linux:
   ```bash
   mysql -u root -p < docs/database/tao_csdl_mysql.sql
   ```
3. Chạy backend với profile `mysql` (thay cho Bước 3 ở trên):

   Windows (PowerShell):
   ```powershell
   .\mvnw.cmd spring-boot:run "-Dspring-boot.run.profiles=mysql"
   ```
   macOS / Linux:
   ```bash
   ./mvnw spring-boot:run -Dspring-boot.run.profiles=mysql
   ```

Bảng do Hibernate tự tạo ở lần chạy đầu; dữ liệu mẫu chỉ nạp khi bảng còn trống nên không bị trùng. Frontend chạy như cũ.

Đổi máy chủ / tài khoản bằng biến môi trường `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASS` (mặc định khớp với script: `localhost:3306`, `quanlynhahang`, `nhahang` / `Nhahang@2026` – **chỉ dùng cho máy dev**).

---

## Cách 4: Chạy bằng Docker

Chỉ cần [Docker Desktop](https://www.docker.com/products/docker-desktop/) (hoặc Docker Engine có Compose), không cần cài Java, Node hay MySQL. Chạy ở thư mục gốc repo:

```powershell
docker compose up -d --build
```

Lần đầu mất vài phút. Mở http://localhost:5173 và đăng nhập bằng [tài khoản mẫu](#tài-khoản-mẫu). Dữ liệu lưu trong MySQL nên tắt đi bật lại vẫn còn.

Tắt hệ thống, giữ dữ liệu:
```powershell
docker compose down
```

Muốn dùng VNPay thì đặt `VNPAY_TMN_CODE` và `VNPAY_HASH_SECRET` như [mục bên dưới](#bật-thanh-toán-vnpay-sandbox) trước khi chạy `docker compose up`. Nếu cổng 5173 đang bận vì `npm run dev`, tắt cửa sổ đó trước.

---

## Tài khoản mẫu

Mật khẩu chung: `123456` (chỉ dùng khi chạy thử).

| Tên đăng nhập | Vai trò | Thấy các màn hình |
|---|---|---|
| `quanly` | Quản lý | Tổng quan, Sơ đồ bàn, Bếp, Báo cáo, Quản lý bàn, Thực đơn, Nhân viên |
| `thungan` | Thu ngân | Sơ đồ bàn (thanh toán) |
| `phucvu` | Phục vụ | Sơ đồ bàn (mở bàn, gọi món) |
| `bep` | Bếp | Bếp |

Kịch bản demo ngắn: `phucvu` mở **Bàn 1** → gọi món → `bep` bấm **Bắt đầu làm** rồi **Xong** → `thungan` chọn Bàn 1 → **Thanh toán** → `quanly` xem **Báo cáo**.

---

## Bật thanh toán VNPay sandbox

Không cấu hình thì 3 hình thức Tiền mặt / Chuyển khoản / Thẻ vẫn chạy bình thường; riêng VNPay hiện "(chưa cấu hình)".

1. Đăng ký tài khoản test tại https://sandbox.vnpayment.vn/devreg/ → VNPay gửi email có **mã TMN** (`vnp_TmnCode`) và **chuỗi bí mật** (`vnp_HashSecret`).
2. Đặt biến môi trường **trước khi** chạy backend – không ghi vào file, không commit:

   Trên máy (PowerShell, chỉ có tác dụng trong cửa sổ đó):
   ```powershell
   $env:VNPAY_TMN_CODE = "<mã TMN>"
   ```
   ```powershell
   $env:VNPAY_HASH_SECRET = "<chuỗi bí mật>"
   ```
   Trên Codespaces: **GitHub → Settings → Codespaces → Secrets → New secret**, thêm `VNPAY_TMN_CODE` và `VNPAY_HASH_SECRET`, chọn repo này, rồi khởi động lại Codespace.
3. Thu ngân chọn **VNPay (trực tuyến)** → sang trang VNPay → thẻ test:

   | Ngân hàng | Số thẻ | Tên chủ thẻ | Ngày phát hành | OTP |
   |---|---|---|---|---|
   | NCB | `9704198526191432198` | `NGUYEN VAN A` | `07/15` | `123456` |

   VNPay trả về trang `/vnpay-ket-qua`; máy chủ kiểm chữ ký HMAC-SHA512 và số tiền rồi mới ghi nhận hóa đơn.

---

## Chạy test và build

```powershell
cd backend
```
```powershell
.\mvnw.cmd test
```
Test tự động dùng H2, không cần MySQL. macOS / Linux: `./mvnw test`.

Thử đột biến phần tính tiền (báo cáo ở `backend/target/pit-reports/index.html`):
```powershell
.\mvnw.cmd test-compile org.pitest:pitest-maven:mutationCoverage
```

```powershell
cd frontend
```
```powershell
npm run build
```
Kết quả build nằm ở `frontend/dist`.

---

## Xử lý lỗi thường gặp

### `java -version` không ra 21 / Maven báo `release version 21 not supported`
Máy đang dùng JDK cũ. Cài JDK 21 rồi đặt biến `JAVA_HOME` trỏ tới thư mục JDK 21, mở lại terminal.

### `Port 8080 was already in use` hoặc Vite chạy sang cổng 5174
Đang có một backend / frontend khác chạy. Tắt cửa sổ terminal cũ (hoặc `Ctrl + C`) rồi chạy lại.

### Trang đăng nhập báo lỗi kết nối / `Lỗi 500` khi đăng nhập
Backend chưa chạy hoặc chưa khởi động xong. Kiểm tra http://localhost:8080/api/health trước, rồi tải lại trang.

### Backend hoặc test dừng ngay lúc khởi động trên máy Windows của công ty
Một số phần mềm bảo mật chặn Java tạo file trong thư mục Temp. Chạy backend kèm thư mục tạm khác:
```powershell
.\mvnw.cmd spring-boot:run "-Dspring-boot.run.jvmArguments=-Djdk.net.unixdomain.tmpdir=C:/Users/Public"
```
Thử đột biến báo `MINION_DIED` cũng do nguyên nhân này, đặt thư mục tạm cho Maven rồi chạy lại:
```powershell
$env:MAVEN_OPTS = "-Djava.io.tmpdir=C:/Users/Public -Djdk.net.unixdomain.tmpdir=C:/Users/Public"
```

### `./mvnw: Permission denied` (macOS / Linux)
```bash
chmod +x backend/mvnw
```

### `Access denied for user 'nhahang'` khi chạy profile `mysql`
Chưa chạy script tạo CSDL ở [Cách 3](#cách-3-lưu-dữ-liệu-lâu-dài-bằng-mysql) bước 2, hoặc đã đổi mật khẩu mà chưa đặt `DB_PASS`.

### Codespaces báo HTTP ERROR 502
1. Chờ 1–2 phút (lần đầu Codespace phải chờ MySQL rồi mới bật backend) rồi Reload.
2. Vẫn lỗi: trong Codespace mở tab **PORTS** → chuột phải dòng **5173** → **Stop Forwarding Port** → bấm **Add Port** → gõ `5173` → Enter → Reload trang.
3. Vẫn lỗi: chạy `bash .devcontainer/chay-demo.sh` trong Terminal và xem `tail -50 /tmp/backend.log`.

### Mạng công ty không mở được `*.github.dev`
Một số mạng nội bộ chặn tên miền của Codespaces. Đổi sang Wi-Fi khác (mạng khách, 4G) để xem.

### Thêm thư viện mới sau khi `git pull` nhưng trang trắng / lỗi import
Chạy lại `npm install` trong `frontend`, rồi `npm run dev`.

---

## Chức năng chính

| Chức năng | Mô tả ngắn |
|---|---|
| Sơ đồ bàn, gọi món | Bàn theo khu vực, màu theo trạng thái; mở bàn, thêm / xóa món, ghi chú |
| Màn hình bếp | Danh sách món chờ / đang làm, cảnh báo món chờ lâu, tự làm mới |
| Thanh toán | Giảm giá (tối đa 50%), VAT 8%, 4 hình thức, in hóa đơn; chỉ thanh toán khi bếp đã làm xong |
| Báo cáo | Doanh thu theo khoảng ngày, biểu đồ, món bán chạy (chỉ Quản lý) |
| Quản trị | Thêm / sửa / ngừng bán món, khu vực và bàn, nhân viên và vai trò |
| Chatbot | Nút 💬 góc phải: trả lời giá món, bàn trống, bếp, doanh thu (Quản lý), giờ mở cửa, cách gọi món / thanh toán… Bot do nhóm tự viết theo luật, không cần API key; gõ "giúp" để xem bot làm được gì |

API dùng token: `POST /api/auth/login` lấy `token`, các lệnh gọi sau gửi header `Authorization: Bearer <token>`.

---

## Quy ước làm việc

- Không commit thẳng lên `main`. Mỗi việc tạo một nhánh từ `develop`: `feature/KAN-<số>-<mo-ta-ngan>`, ví dụ `feature/KAN-5-api-mon-an`.
- Commit message bắt đầu bằng mã Jira: `KAN-5: them API danh sach mon an`.
- Xong việc mở Pull Request vào `develop`, cần 1 người review rồi mới merge. Phát hành bằng Pull Request `develop` → `main`.
- Không commit mật khẩu, khóa VNPay hay file `.env`.
- Mỗi Pull Request tự chạy pipeline [CI](.github/workflows/ci.yml): test đơn vị, test API, thử đột biến, lint, build, rồi dựng và gọi thử bằng Docker. Pipeline xanh mới gộp.
- Phát hành: cập nhật [CHANGELOG.md](CHANGELOG.md), gộp vào `main`, rồi gắn thẻ `vCHÍNH.PHỤ.VÁ` trên `main`. Pipeline tự tạo bản phát hành trên GitHub và đưa ảnh Docker lên GitHub Container Registry.

| Vai trò | Nhiệm vụ chính |
|---|---|
| PM | Lập kế hoạch sprint, quản lý backlog trên Jira, theo dõi tiến độ |
| BA | Thu thập yêu cầu, viết user story + tiêu chí nghiệm thu, test nghiệm thu |
| DEV | Thiết kế, lập trình backend/frontend, review code, viết test |
