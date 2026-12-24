# Ve cac so do cho bao cao bang Pillow (may khong co matplotlib)
import math, os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "anh")
F = "C:/Windows/Fonts/"
def font(sz, bold=False):
    return ImageFont.truetype(F + ("arialbd.ttf" if bold else "arial.ttf"), sz)

XANH = (22, 119, 255); XANH_NHAT = (230, 241, 255); XAM = (90, 90, 90)
CAM = (250, 140, 22); CAM_NHAT = (255, 243, 224); LUC = (82, 196, 26); LUC_NHAT = (237, 249, 230)
TIM = (114, 46, 209); TIM_NHAT = (243, 236, 252); DEN = (30, 30, 30)

def chu_giua(d, box, text, f, fill=DEN):
    x0, y0, x1, y1 = box
    lines = text.split("\n")
    hs = [d.textbbox((0, 0), l, font=f) for l in lines]
    tot = sum(b[3] - b[1] for b in hs) + 6 * (len(lines) - 1)
    y = (y0 + y1) / 2 - tot / 2
    for l, b in zip(lines, hs):
        w = b[2] - b[0]
        d.text(((x0 + x1) / 2 - w / 2, y - b[1]), l, font=f, fill=fill)
        y += (b[3] - b[1]) + 6

def mui_ten(d, p0, p1, fill=XAM, w=3, dau=14, net_dut=False):
    if net_dut:
        L = math.dist(p0, p1); n = int(L // 14)
        for i in range(0, n, 2):
            a = (p0[0] + (p1[0]-p0[0]) * i / n, p0[1] + (p1[1]-p0[1]) * i / n)
            b = (p0[0] + (p1[0]-p0[0]) * (i+1) / n, p0[1] + (p1[1]-p0[1]) * (i+1) / n)
            d.line([a, b], fill=fill, width=w)
    else:
        d.line([p0, p1], fill=fill, width=w)
    if dau:
        ang = math.atan2(p1[1]-p0[1], p1[0]-p0[0])
        pts = [p1, (p1[0]-dau*math.cos(ang-0.4), p1[1]-dau*math.sin(ang-0.4)),
               (p1[0]-dau*math.cos(ang+0.4), p1[1]-dau*math.sin(ang+0.4))]
        d.polygon(pts, fill=fill)

def nguoi(d, cx, cy, ten, f):
    d.ellipse([cx-16, cy-60, cx+16, cy-28], outline=DEN, width=3)
    d.line([cx, cy-28, cx, cy+12], fill=DEN, width=3)
    d.line([cx-26, cy-14, cx+26, cy-14], fill=DEN, width=3)
    d.line([cx, cy+12, cx-22, cy+44], fill=DEN, width=3)
    d.line([cx, cy+12, cx+22, cy+44], fill=DEN, width=3)
    chu_giua(d, (cx-90, cy+50, cx+90, cy+80), ten, f)

# ---------------- 1. So do use case ----------------
def tam_giac_rong(d, p0, p1, fill=XAM):
    ang = math.atan2(p1[1]-p0[1], p1[0]-p0[0]); L = 20
    pts = [p1, (p1[0]-L*math.cos(ang-0.45), p1[1]-L*math.sin(ang-0.45)),
           (p1[0]-L*math.cos(ang+0.45), p1[1]-L*math.sin(ang+0.45))]
    d.polygon(pts, fill="white", outline=fill)

def use_case():
    W, H = 1900, 1330
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    fb, f, ft = font(26, True), font(22), font(30, True)
    d.rounded_rectangle([380, 30, 1520, 1150], 20, outline=XANH, width=4)
    chu_giua(d, (380, 40, 1520, 90), "Hệ thống Quản lý nhà hàng – Nhóm 10", ft, XANH)
    uc = {
        "sd": ("Xem sơ đồ bàn", 950, 150),
        "mb": ("Mở bàn", 680, 290), "gm": ("Gọi món, ghi chú", 680, 400),
        "xm": ("Xóa món chưa làm /\nHủy bàn", 680, 510),
        "bep": ("Xem món chờ, cập nhật\ntrạng thái món", 680, 690),
        "tt": ("Thanh toán hóa đơn\n(giảm giá, VAT 8%)", 1220, 290),
        "vnp": ("Thanh toán qua VNPay", 1220, 420), "in": ("In hóa đơn", 1220, 530),
        "bc": ("Báo cáo doanh thu,\nmón bán chạy", 1220, 660), "qb": ("Quản lý khu vực, bàn", 1220, 770),
        "td": ("Quản lý thực đơn", 1220, 880), "nv": ("Quản lý nhân viên,\nvai trò", 1220, 990),
        "dn": ("Đăng nhập / Đăng xuất", 680, 900), "cb": ("Hỏi chatbot hỗ trợ", 680, 1040),
    }
    rx, ry = 210, 48
    actors = {"pv": ("Phục vụ", 200, 380), "bep": ("Bếp", 200, 700), "nvien": ("Nhân viên", 200, 990),
              "tn": ("Thu ngân", 1700, 380), "ql": ("Quản lý", 1700, 820)}
    lk = {"pv": ["sd", "mb", "gm", "xm"], "bep": ["bep"], "nvien": ["dn", "cb"],
          "tn": ["sd", "tt", "vnp", "in"], "ql": ["tt", "bc", "qb", "td", "nv"]}
    for a, ds in lk.items():
        ax, ay = actors[a][1], actors[a][2] - 20
        for u in ds:
            _, x, y = uc[u]
            ex = x - rx if ax < x else x + rx
            d.line([(ax + (32 if ax < x else -32), ay), (ex, y)], fill=(120, 120, 120), width=2)
    for k, (t, x, y) in uc.items():
        d.ellipse([x-rx, y-ry, x+rx, y+ry], fill=XANH_NHAT, outline=XANH, width=3)
        chu_giua(d, (x-rx, y-ry, x+rx, y+ry), t, f)
    for k, (t, x, y) in actors.items():
        nguoi(d, x, y, t, fb)
    # Tong quat hoa: 4 vai tro deu la Nhan vien
    g = (130, 125, 125)
    d.line([(200, 780), (200, 915)], fill=g, width=2); tam_giac_rong(d, (200, 780), (200, 925), g)
    d.line([(140, 330), (80, 330), (80, 950), (160, 950)], fill=g, width=2); tam_giac_rong(d, (80, 950), (166, 950), g)
    for yy in (430, 870):
        d.line([(1700, yy+5), (1700, yy+30)], fill=g, width=2) if False else None
    d.line([(1760, 330), (1840, 330), (1840, 1250), (200, 1250), (200, 1095)], fill=g, width=2)
    d.line([(1740, 790), (1840, 790)], fill=g, width=2)
    tam_giac_rong(d, (200, 1250), (200, 1085), g)
    d.text((240, 1200), "Tổng quát hóa: Phục vụ, Bếp, Thu ngân, Quản lý đều là Nhân viên", font=font(20), fill=XAM)
    mui_ten(d, (1220, 420 - ry), (1220, 290 + ry), fill=CAM, w=2, net_dut=True)
    d.text((1240, 344), "«extend»", font=font(20), fill=CAM)
    im.save(os.path.join(OUT, "sd_use_case.png"))

# ---------------- 2. ERD ----------------
def bang(d, x, y, w, ten, cot, mau=XANH, nhat=XANH_NHAT):
    fh, fc = font(22, True), font(19)
    h = 44 + 30 * len(cot) + 10
    d.rectangle([x, y, x+w, y+h], fill="white", outline=mau, width=3)
    d.rectangle([x, y, x+w, y+44], fill=mau)
    chu_giua(d, (x, y, x+w, y+44), ten, fh, "white")
    for i, c in enumerate(cot):
        yy = y + 50 + 30 * i
        if c.startswith("PK"):
            d.rectangle([x+3, yy-2, x+w-3, yy+26], fill=nhat)
        d.text((x+12, yy), c, font=fc, fill=DEN)
    return (x, y, x+w, y+h)

def erd():
    W, H = 1900, 1180
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    kv = bang(d, 60, 60, 340, "KhuVuc", ["PK  maKV : BIGINT", "tenKV : VARCHAR(50) UNIQUE"])
    ban = bang(d, 60, 330, 340, "Ban", ["PK  maBan : BIGINT", "tenBan : VARCHAR(30)", "soGhe : INT",
              "FK  ma_kv → KhuVuc", "trangThai : TRONG | CO_KHACH"])
    hd = bang(d, 620, 280, 400, "HoaDon", ["PK  maHD : BIGINT", "FK  ma_ban → Ban", "nhanVienMo, thuNgan",
              "gioVao, gioRa : DATETIME", "trangThai : DANG_PHUC_VU |", "      DA_THANH_TOAN | DA_HUY",
              "giamGiaPhanTram : INT", "tamTinh, tienGiam : DECIMAL", "tienVat, tongTien : DECIMAL",
              "hinhThucThanhToan"])
    ct = bang(d, 620, 760, 400, "ChiTietHoaDon", ["PK  id : BIGINT", "FK  ma_hd → HoaDon", "FK  ma_mon → MonAn",
              "tenMon, donGia (chốt lúc gọi)", "soLuong : INT, ghiChu", "trangThaiBep : CHO_LAM |",
              "      DANG_LAM | DA_XONG", "thoiGianGoi : DATETIME"])
    mon = bang(d, 1230, 800, 340, "MonAn", ["PK  maMon : BIGINT", "tenMon : VARCHAR", "donGia : DECIMAL",
              "conBan : BOOLEAN"])
    gd = bang(d, 1230, 360, 380, "GiaoDichVnPay", ["PK  maGiaoDich : VARCHAR(40)", "maHD (tham chiếu)",
              "soTien, giamGiaPhanTram", "thuNgan, taoLuc", "trangThai : CHO_THANH_TOAN |",
              "      THANH_CONG | THAT_BAI", "maPhanHoi, maGiaoDichVnp", "nganHang, capNhatLuc"],
              CAM, CAM_NHAT)
    nv = bang(d, 1230, 20, 380, "NhanVien", ["PK  maNV : BIGINT", "tenDangNhap UNIQUE", "matKhauHash (BCrypt)",
              "hoTen", "vaiTro : QUAN_LY | THU_NGAN", "      | PHUC_VU | BEP", "hoatDong : BOOLEAN"],
              TIM, TIM_NHAT)
    f = font(22, True)
    def lien_ket(p0, p1, n0, n1):
        d.line([p0, p1], fill=XAM, width=3)
        if p0[0] == p1[0]:   # doc
            s0 = 1 if p1[1] > p0[1] else -1
            d.text((p0[0]+10, p0[1]+ (6 if s0 > 0 else -34)), n0, font=f, fill=CAM)
            d.text((p1[0]+10, p1[1]+ (-34 if s0 > 0 else 6)), n1, font=f, fill=CAM)
        else:                # ngang
            s0 = 1 if p1[0] > p0[0] else -1
            d.text((p0[0] + (8 if s0 > 0 else -22), p0[1]-32), n0, font=f, fill=CAM)
            d.text((p1[0] + (-22 if s0 > 0 else 8), p1[1]-32), n1, font=f, fill=CAM)
    lien_ket((230, kv[3]), (230, ban[1]), "1", "n")
    lien_ket((ban[2], 420), (hd[0], 420), "1", "n")
    lien_ket((820, hd[3]), (820, ct[1]), "1", "n")
    lien_ket((mon[0], 900), (ct[2], 900), "1", "n")
    mui_ten(d, (gd[0], 480), (hd[2], 480), fill=CAM, w=2, net_dut=True)
    d.text((1040, 440), "n : 1", font=f, fill=CAM)
    d.text((60, 1110), "Ghi chú: đường liền = khóa ngoại JPA (@ManyToOne); đường đứt = tham chiếu theo mã (không ràng buộc). "
           "NhanVien liên hệ HoaDon qua tên người mở bàn / thu ngân.", font=font(19), fill=XAM)
    im.save(os.path.join(OUT, "sd_erd.png"))

# ---------------- 3. Kien truc ----------------
def kien_truc():
    W, H = 1800, 900
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    fb, f, fs = font(26, True), font(22), font(19)
    def khoi(b, t, mau, nhat, fnt=f):
        d.rounded_rectangle(b, 16, fill=nhat, outline=mau, width=3); chu_giua(d, b, t, fnt)
    # client
    d.rounded_rectangle([40, 60, 520, 840], 20, outline=XANH, width=3)
    chu_giua(d, (40, 70, 520, 110), "Trình duyệt – Frontend", fb, XANH)
    khoi([80, 140, 480, 240], "React 18 + Vite 4.5", XANH, XANH_NHAT)
    khoi([80, 270, 480, 400], "Giao diện nền tối\n(Material UI 9)\n10 trang + Chatbot", XANH, XANH_NHAT)
    khoi([80, 430, 480, 530], "api.js – fetch + token\n(Authorization: Bearer)", XANH, XANH_NHAT)
    khoi([80, 560, 480, 660], "Menu theo vai trò", XANH, XANH_NHAT)
    # server
    d.rounded_rectangle([680, 60, 1240, 840], 20, outline=LUC, width=3)
    chu_giua(d, (680, 70, 1240, 110), "Backend – Spring Boot 4.1 / Java 21", fb, LUC)
    khoi([720, 140, 1200, 230], "AuthInterceptor\n(kiểm token + @YeuCauVaiTro)", LUC, LUC_NHAT)
    khoi([720, 260, 1200, 350], "Controller (REST /api/...)\n11 controller", LUC, LUC_NHAT)
    khoi([720, 380, 1200, 470], "Service – quy tắc nghiệp vụ\n8 service nghiệp vụ + Auth, Chatbot", LUC, LUC_NHAT)
    khoi([720, 500, 1200, 590], "Repository (Spring Data JPA)", LUC, LUC_NHAT)
    khoi([720, 620, 1200, 710], "Entity (7 bảng) + Hibernate", LUC, LUC_NHAT)
    for y in (230, 350, 470, 590):
        mui_ten(d, (960, y), (960, y + 30), fill=LUC, dau=10)
    # db + vnpay
    khoi([1380, 520, 1760, 700], "Cơ sở dữ liệu\nH2 (mặc định, trong RAM)\nMySQL 8 (profile mysql)", CAM, CAM_NHAT)
    khoi([1380, 140, 1760, 320], "Cổng VNPay sandbox\n(ký HMAC-SHA512,\nReturn URL + IPN)", TIM, TIM_NHAT)
    mui_ten(d, (480, 480), (720, 305), fill=XAM)
    d.text((500, 330), "HTTP/JSON qua\nproxy Vite /api", font=fs, fill=XAM)
    mui_ten(d, (720, 330), (480, 500), fill=XAM)
    mui_ten(d, (1200, 665), (1380, 620), fill=XAM)
    d.text((1230, 680), "JDBC", font=fs, fill=XAM)
    mui_ten(d, (1200, 185), (1380, 220), fill=TIM)
    mui_ten(d, (1380, 270), (1200, 300), fill=TIM)
    d.text((1230, 120), "chuyển hướng / IPN", font=fs, fill=TIM)
    d.text((40, 860), "Triển khai: chạy trên máy cá nhân hoặc GitHub Codespaces (devcontainer Java 21 + Node 20 + MySQL).",
           font=fs, fill=XAM)
    im.save(os.path.join(OUT, "sd_kien_truc.png"))

# ---------------- 4. So do tuan tu goi mon -> thanh toan ----------------
def tuan_tu():
    W, H = 1800, 1180
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    fb, f = font(23, True), font(20)
    cols = [("Phục vụ", 140), ("Giao diện\nReact", 450), ("Backend\nSpring Boot", 800), ("CSDL", 1110),
            ("Bếp", 1380), ("Thu ngân", 1650)]
    for t, x in cols:
        d.rounded_rectangle([x-110, 30, x+110, 110], 12, fill=XANH_NHAT, outline=XANH, width=3)
        chu_giua(d, (x-110, 30, x+110, 110), t, fb)
        for y in range(110, 1150, 16):
            d.line([(x, y), (x, y+8)], fill=(170, 170, 170), width=2)
    X = dict((t.split("\n")[0], x) for t, x in cols)
    buoc = [
        ("Phục vụ", "Giao diện", "1. Chọn bàn trống, bấm Mở bàn"),
        ("Giao diện", "Backend", "2. POST /api/ban/{maBan}/mo-ban"),
        ("Backend", "CSDL", "3. Tạo HoaDon, Ban = CO_KHACH"),
        ("Phục vụ", "Giao diện", "4. Chọn món, SL, ghi chú → Gọi món"),
        ("Giao diện", "Backend", "5. POST /api/hoa-don/{maHD}/mon"),
        ("Backend", "CSDL", "6. Lưu ChiTietHoaDon (CHO_LAM)"),
        ("Bếp", "Backend", "7. GET /api/bep/mon-cho (5 giây/lần)"),
        ("Bếp", "Backend", "8. PUT trạng thái DANG_LAM → DA_XONG"),
        ("Thu ngân", "Backend", "9. GET /tam-tinh?giamGia=…"),
        ("Backend", "Thu ngân", "10. Tạm tính + VAT 8% + tổng"),
        ("Thu ngân", "Backend", "11. POST /thanh-toan (hình thức)"),
        ("Backend", "CSDL", "12. Bếp xong hết → DA_THANH_TOAN, Bàn = TRONG"),
    ]
    y = 160
    for a, b, t in buoc:
        x0, x1 = X[a], X[b]
        back = b in ("Thu ngân",) and a == "Backend"
        mui_ten(d, (x0, y), (x1 + (-8 if x1 > x0 else 8), y), fill=(CAM if back else XAM), w=3, net_dut=back)
        tx = min(x0, x1) + 14
        d.text((tx, y - 30), t, font=f, fill=DEN)
        y += 80 if "\n" not in t else 95
    im.save(os.path.join(OUT, "sd_tuan_tu.png"))

# ---------------- 5. Trang thai ----------------
def trang_thai():
    W, H = 1800, 560
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    fb, f = font(24, True), font(20)
    d.text((40, 20), "a) Trạng thái món trong bếp (ChiTietHoaDon.trangThaiBep)", font=fb, fill=XANH)
    st = [("CHO_LAM\nChờ làm", 200), ("DANG_LAM\nĐang làm", 650), ("DA_XONG\nĐã xong", 1100)]
    for t, x in st:
        d.rounded_rectangle([x-150, 80, x+150, 180], 40, fill=XANH_NHAT, outline=XANH, width=3)
        chu_giua(d, (x-150, 80, x+150, 180), t, fb)
    mui_ten(d, (350, 130), (500, 130)); d.text((360, 90), "Bắt đầu làm", font=f, fill=XAM)
    mui_ten(d, (800, 130), (950, 130)); d.text((830, 90), "Xong", font=f, fill=XAM)
    d.text((1290, 90), "Không cho quay lại\ntrạng thái trước.\nChỉ xóa được món\nkhi còn CHO_LAM.", font=f, fill=CAM)
    d.text((40, 260), "b) Trạng thái bàn và hóa đơn", font=fb, fill=XANH)
    st2 = [("TRONG\nBàn trống", 200), ("CO_KHACH\nHĐ DANG_PHUC_VU", 700), ("DA_THANH_TOAN\nBàn về TRONG", 1250)]
    for t, x in st2:
        d.rounded_rectangle([x-180, 320, x+180, 420], 40, fill=LUC_NHAT, outline=LUC, width=3)
        chu_giua(d, (x-180, 320, x+180, 420), t, fb)
    mui_ten(d, (380, 370), (520, 370)); d.text((390, 330), "Mở bàn", font=f, fill=XAM)
    mui_ten(d, (880, 370), (1070, 370)); d.text((890, 300), "Thanh toán\n(bếp xong hết)", font=f, fill=XAM)
    d.line([(700, 420), (700, 500), (200, 500)], fill=CAM, width=3)
    mui_ten(d, (200, 500), (200, 420), fill=CAM)
    d.text((290, 505), "Hủy bàn (chỉ khi chưa gọi món) → HĐ DA_HUY", font=f, fill=CAM)
    im.save(os.path.join(OUT, "sd_trang_thai.png"))

# ---------------- 6. Quy trinh Git ----------------
def quy_trinh_git():
    W, H = 1800, 520
    im = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(im)
    fb, f = font(23, True), font(20)
    st = [("Issue Jira\nKAN-xx", XANH, XANH_NHAT), ("Nhánh\nfeature/KAN-xx-...", XANH, XANH_NHAT),
          ("Commit\n\"KAN-xx: ...\"", XANH, XANH_NHAT), ("Pull Request\n→ develop", CAM, CAM_NHAT),
          ("CI + rà soát\n(GitHub Actions)", CAM, CAM_NHAT), ("Merge vào\ndevelop", LUC, LUC_NHAT),
          ("PR phát hành\ndevelop → main", LUC, LUC_NHAT)]
    w, gap, x = 215, 30, 30
    for i, (t, m, n) in enumerate(st):
        d.rounded_rectangle([x, 120, x+w, 260], 16, fill=n, outline=m, width=3)
        chu_giua(d, (x, 120, x+w, 260), t, fb if i in (0, 6) else f)
        if i < len(st) - 1:
            mui_ten(d, (x+w+2, 190), (x+w+gap-2, 190), dau=10)
        x += w + gap
    d.text((30, 40), "Quy trình làm một chức năng ", font=font(26, True), fill=DEN)
    d.text((30, 320), "• Nhánh chính: main (bản phát hành) và develop (tích hợp). Không commit thẳng lên main.", font=f, fill=XAM)
    d.text((30, 360), "• Mỗi issue một nhánh feature, tên nhánh và commit đều mang mã issue để Jira tự liên kết.", font=f, fill=XAM)
    d.text((30, 400), "• Mỗi Pull Request chạy pipeline CI: test, thử đột biến, lint, build, dựng và gọi thử bằng Docker.", font=f, fill=XAM)
    d.text((30, 440), "• Issue chuyển To Do → In Progress → In Review → Done theo trạng thái PR.", font=f, fill=XAM)
    im.save(os.path.join(OUT, "sd_quy_trinh_git.png"))

if __name__ == "__main__":
  for fn in (use_case, erd, kien_truc, tuan_tu, trang_thai, quy_trinh_git):
    fn(); print("ok", fn.__name__)
