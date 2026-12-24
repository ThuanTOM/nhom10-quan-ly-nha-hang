# -*- coding: utf-8 -*-
# So do cho bao cao 5 chuong: DFD, C4, hoat dong, lop, wireframe, mau bieu.
import os, math
from PIL import Image, ImageDraw
from ve_so_do import (font, chu_giua, mui_ten, OUT, XANH, XANH_NHAT, XAM, CAM, CAM_NHAT, LUC, LUC_NHAT, TIM, TIM_NHAT, DEN)
def moi(W, H): im = Image.new("RGB", (W, H), "white"); return im, ImageDraw.Draw(im)
def luu(im, t): im.save(os.path.join(OUT, t)); print("ok", t)
def nhan(d, x, y, t, f, mau=DEN):
    b = d.multiline_textbbox((0, 0), t, font=f, align="center"); w, h = b[2]-b[0], b[3]-b[1]
    d.rectangle([x-w/2-4, y-h/2-3, x+w/2+4, y+h/2+3], fill="white")
    d.multiline_text((x-w/2-b[0], y-h/2-b[1]), t, font=f, fill=mau, align="center")
def tt(d, b, t, f): d.rectangle(b, fill=CAM_NHAT, outline=CAM, width=3); chu_giua(d, b, t, f)
def tien_trinh(d, cx, cy, r, ma, ten, f):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=XANH_NHAT, outline=XANH, width=3)
    chu_giua(d, (cx-r, cy-r+8, cx+r, cy-r+44), ma, font(22, True), XANH); chu_giua(d, (cx-r, cy-r+30, cx+r, cy+r), ten, f)
def kho(d, b, t, f):
    x0, y0, x1, y1 = b; d.rectangle(b, fill=LUC_NHAT); d.line([x0, y0, x1, y0], fill=LUC, width=4); d.line([x0, y1, x1, y1], fill=LUC, width=4); chu_giua(d, b, t, f)
def tren_tron(cx, cy, r, px, py):
    a = math.atan2(py-cy, px-cx); return (cx+r*math.cos(a), cy+r*math.sin(a))

# ---- DFD tung yeu cau: thuc the trai, tien trinh giua, kho phai
def dfd(file, ma, ten, thuc_the, khos, luong):
    n = len(khos); H = max(290, 40 + n*105); im, d = moi(1500, H); f, fb = font(26), font(27, True); cy = H/2; cx, r = 740, 112
    tt(d, [40, cy-50, 300, cy+50], thuc_the, fb); tien_trinh(d, cx, cy, r, ma, ten, f)
    yk = {k: cy + (i-(n-1)/2)*105 for i, k in enumerate(khos)}
    for k, y in yk.items(): kho(d, [1150, y-32, 1460, y+32], k, fb)
    E = [l for l in luong if thuc_the in l[1:]]
    for i, (c, a, b) in enumerate(E):
        y = cy + (i-(len(E)-1)/2)*56; dx = math.sqrt(max(0, r*r-(y-cy)**2)); p, q = (300, y), (cx-dx, y)
        if a == "P": p, q = q, p
        mui_ten(d, p, q); nhan(d, 460, y, c, fb, CAM)
    for k in khos:
        L = [l for l in luong if k in l[1:]]
        for i, (c, a, b) in enumerate(L):
            o = (i-(len(L)-1)/2)*30; q = (1150, yk[k]+o); p = tren_tron(cx, cy, r, 1150, yk[k]+o*2.2)
            p0, p1 = (p, q) if a == "P" else (q, p); mui_ten(d, p0, p1)
            t = .72 if len(L) > 1 and i else .5; nhan(d, p[0]+(q[0]-p[0])*t, p[1]+(q[1]-p[1])*t, c, fb, CAM)
    luu(im, file)
P = "P"
dfd("dfd_req01.png", "1", "Đăng nhập", "Nhân viên", ["NhanVien", "PhienDangNhap"], [("D1", "Nhân viên", P), ("D2", "NhanVien", P), ("D3", P, "PhienDangNhap"), ("D4", P, "Nhân viên")])
dfd("dfd_req02.png", "2", "Xem sơ đồ,\nmở bàn", "Phục vụ", ["Ban", "HoaDon"], [("D1", "Phục vụ", P), ("D2", "Ban", P), ("D3", P, "Ban"), ("D4", "HoaDon", P), ("D5", P, "HoaDon"), ("D6", P, "Phục vụ")])
dfd("dfd_req03.png", "3", "Gọi món", "Phục vụ", ["HoaDon", "MonAn", "ChiTietHoaDon"], [("D1", "Phục vụ", P), ("D2", "HoaDon", P), ("D3", "MonAn", P), ("D4", P, "ChiTietHoaDon"), ("D5", P, "Phục vụ")])
dfd("dfd_req04.png", "4", "Xử lý món\ntại bếp", "Bếp", ["HoaDon", "ChiTietHoaDon"], [("D1", "Bếp", P), ("D2", "HoaDon", P), ("D3", "ChiTietHoaDon", P), ("D4", P, "ChiTietHoaDon"), ("D5", P, "Bếp")])
dfd("dfd_req05.png", "5", "Thanh toán", "Thu ngân", ["ChiTietHoaDon", "HoaDon", "Ban"], [("D1", "Thu ngân", P), ("D2", "ChiTietHoaDon", P), ("D3", "HoaDon", P), ("D4", P, "HoaDon"), ("D5", P, "Ban"), ("D6", P, "Thu ngân")])
dfd("dfd_req06.png", "6", "Báo cáo\ndoanh thu", "Quản lý", ["HoaDon", "ChiTietHoaDon"], [("D1", "Quản lý", P), ("D2", "HoaDon", P), ("D3", "ChiTietHoaDon", P), ("D4", P, "Quản lý")])

def muc0():
    im, d = moi(1600, 780); f, fb = font(23), font(27, True); cx, cy, r = 800, 390, 150
    d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=XANH_NHAT, outline=XANH, width=4); chu_giua(d, (cx-r, cy-r, cx+r, cy+r), "0\nHệ thống\nquản lý\nnhà hàng", fb)
    NH = []
    E = [("Phục vụ", 40, 130, "mã bàn, món, ghi chú", "sơ đồ bàn, hóa đơn"), ("Bếp", 40, 560, "trạng thái món mới", "món cần làm"),
         ("Thu ngân", 1320, 60, "giảm giá, hình thức", "bảng tính, hóa đơn"), ("Quản lý", 1320, 350, "danh mục, khoảng ngày", "báo cáo, danh sách"), ("VNPay", 1320, 630, "kết quả giao dịch", "yêu cầu thanh toán")]
    for t, x, y, vao, ra in E:
        tt(d, [x, y, x+240, y+90], t, fb); trai = x < cx; ex = x+240 if trai else x
        for o, l, v in ((-20, vao, True), (22, ra, False)):
            e = (ex, y+45+o); p = tren_tron(cx, cy, r, ex, y+45+o*2.4); mui_ten(d, *((e, p) if v else (p, e))); k = .33 if v == (t != "Bếp") else .66; NH.append((e[0]+(p[0]-e[0])*k, e[1]+(p[1]-e[1])*k, l))
    for a, b_, l in NH: nhan(d, a, b_, l, f)
    luu(im, "dfd_muc0.png")
muc0()

def muc1():
    im, d = moi(1700, 1120); f, fb = font(22), font(24, True); R = 78
    pr = {"1": ("Đăng nhập", 470, 1000), "2": ("Xem sơ đồ,\nmở bàn", 470, 120), "3": ("Gọi món", 470, 370), "4": ("Xử lý món\ntại bếp", 470, 610),
          "5": ("Thanh toán", 1230, 150), "6": ("Báo cáo\ndoanh thu", 1230, 560), "7": ("Quản lý\ndanh mục", 1230, 860), "8": ("Thanh toán\nVNPay", 1230, 350)}
    ks = {"Ban": 80, "HoaDon": 225, "ChiTietHoaDon": 370, "GiaoDichVnPay": 500, "MonAn": 640, "KhuVuc": 760, "Ban ": 850, "NhanVien": 950, "PhienDangNhap": 1060}
    en = {"Phục vụ": (40, 245), "Bếp": (40, 610), "Nhân viên": (40, 1000), "Thu ngân": (1480, 150), "VNPay": (1480, 350), "Quản lý": (1480, 710)}
    def dk(k, ma): return (720 if pr[ma][1] < 850 else 980, ks[k])
    L = [("2","Ban","rw"),("2","HoaDon","rw"),("3","HoaDon","r"),("3","ChiTietHoaDon","w"),("3","MonAn","r"),("4","ChiTietHoaDon","rw"),("4","HoaDon","r"),
         ("5","Ban","w"),("5","HoaDon","rw"),("5","ChiTietHoaDon","r"),("8","GiaoDichVnPay","rw"),("6","HoaDon","r"),("6","ChiTietHoaDon","r"),
         ("7","MonAn","rw"),("7","KhuVuc","rw"),("7","Ban ","rw"),("7","NhanVien","rw"),("1","NhanVien","r"),("1","PhienDangNhap","w")]
    def dau(p, q, mau): mui_ten(d, p, q, fill=mau, w=2, dau=13)
    for ma, k, c in L:
        q = dk(k, ma); p = tren_tron(pr[ma][1], pr[ma][2], R, *q)
        if "w" in c: dau(p, q, XAM)
        if "r" in c: dau(q, p, XAM)
    for e, ms in (("Phục vụ", "23"), ("Bếp", "4"), ("Nhân viên", "1"), ("Thu ngân", "5"), ("VNPay", "8"), ("Quản lý", "67")):
        x, y = en[e]; ex = x+180 if x < 850 else x
        for m in ms: p = tren_tron(pr[m][1], pr[m][2], R, ex, y); dau((ex, y), p, CAM); dau(p, (ex, y), CAM)
    a, b = pr["8"], pr["5"]; dau((a[1], a[2]-R), (b[1], b[2]+R), XAM); nhan(d, a[1]+2, 250, "ghi nhận", font(20))
    for m, (t, x, y) in pr.items(): tien_trinh(d, x, y, R, m, t, f)
    for k, y in ks.items(): kho(d, [720, y-26, 980, y+26], k.strip(), fb)
    for e, (x, y) in en.items(): tt(d, [x, y-38, x+180, y+38], e, fb)
    luu(im, "dfd_muc1.png")
muc1()

# ---- DFD phan ra cua tung xu ly: day buoc nam ngang, kho o duoi
def chuoi(file, thuc_the, buoc, khos, vao, giua, ra):
    im, d = moi(1600, 400); f, fb, fs = font(22), font(25, True), font(21); r, cy = 84, 170; n = len(buoc); x0 = 480; b = (1500-x0)/(n-1)
    X = [x0+i*b for i in range(n)]; tt(d, [20, cy-42, 220, cy+42], thuc_the, fb)
    mui_ten(d, (220, cy), (X[0]-r, cy)); nhan(d, (220+X[0]-r)/2-4, cy-38, vao, fs)
    for i in range(n-1): mui_ten(d, (X[i]+r, cy), (X[i+1]-r, cy)); nhan(d, (X[i]+X[i+1])/2, cy-34, giua[i], fs)
    d.line([(X[-1], cy-r), (X[-1], 32), (120, 32)], fill=XAM, width=3); mui_ten(d, (120, 32), (120, cy-42)); nhan(d, 700, 32, ra, fs)
    for i, (m, t) in enumerate(buoc): tien_trinh(d, X[i], cy, r, m, t, f)
    for ten, i, kieu, o in khos:
        kx = X[i]+o; kho(d, [kx-120, 338, kx+120, 386], ten, font(23, True)); p, q = tren_tron(X[i], cy, r, kx, 338), (kx, 338)
        if "w" in kieu: mui_ten(d, p, q)
        if "r" in kieu: mui_ten(d, q, p)
    luu(im, file)
chuoi("xl01.png", "Nhân viên", [("1.1", "Tìm\ntài khoản"), ("1.2", "So khớp\nmật khẩu"), ("1.3", "Tạo phiên")], [("NhanVien", 0, "r", 0), ("PhienDangNhap", 2, "w", -30)], "tên, mật khẩu", ["tài khoản", "đã xác thực"], "mã phiên, vai trò hoặc lý do từ chối")
chuoi("xl02.png", "Phục vụ", [("2.1", "Kiểm tra\nbàn trống"), ("2.2", "Tạo\nhóa đơn"), ("2.3", "Đổi trạng\nthái bàn")], [("Ban", 0, "r", 0), ("HoaDon", 1, "w", 0), ("Ban", 2, "w", -30)], "mã bàn", ["bàn trống", "hóa đơn mới"], "hóa đơn đang phục vụ hoặc lý do từ chối")
chuoi("xl03.png", "Phục vụ", [("3.1", "Kiểm tra\nhóa đơn, SL"), ("3.2", "Lấy món,\nchốt giá"), ("3.3", "Ghi chi tiết,\ntạm tính")], [("HoaDon", 0, "r", 0), ("MonAn", 1, "r", 0), ("ChiTietHoaDon", 2, "w", -30)], "món, SL,\nghi chú", ["yêu cầu hợp lệ", "tên, đơn giá"], "hóa đơn đã cập nhật hoặc lý do từ chối")
chuoi("xl04.png", "Bếp", [("4.1", "Tìm món,\nkiểm hóa đơn"), ("4.2", "Kiểm chiều\nchuyển"), ("4.3", "Ghi trạng\nthái mới")], [("ChiTietHoaDon", 0, "r", -130), ("HoaDon", 0, "r", 140), ("ChiTietHoaDon", 2, "w", -30)], "mã chi tiết,\ntrạng thái", ["trạng thái cũ", "hợp lệ"], "món đã cập nhật hoặc lý do từ chối")
chuoi("xl05.png", "Thu ngân", [("5.1", "Kiểm tra\nđiều kiện"), ("5.2", "Tính tiền"), ("5.3", "Ghi nhận,\ntrả bàn")], [("HoaDon", 0, "r", -130), ("ChiTietHoaDon", 0, "r", 140), ("HoaDon", 2, "w", -290), ("Ban", 2, "w", -28)], "giảm giá,\nhình thức", ["tạm tính", "bảng tính"], "hóa đơn đã thanh toán hoặc lý do từ chối")
chuoi("xl06.png", "VNPay", [("8.1", "Kiểm\nchữ ký"), ("8.2", "Đối chiếu\ngiao dịch"), ("8.3", "Ghi nhận\nmột lần")], [("GiaoDichVnPay", 1, "r", 110), ("GiaoDichVnPay", 2, "w", -400), ("HoaDon", 2, "w", -28)], "tham số,\nchữ ký", ["dữ liệu tin cậy", "khớp số tiền"], "mã phản hồi 00, 01, 02, 04 hoặc 97")
chuoi("xl07.png", "Quản lý", [("6.1", "Kiểm tra\nkhoảng ngày"), ("6.2", "Lấy hóa đơn\nđã trả"), ("6.3", "Gộp ngày,\nxếp món")], [("HoaDon", 1, "r", -130), ("ChiTietHoaDon", 1, "r", 140)], "từ ngày,\nđến ngày", ["hợp lệ", "danh sách HĐ"], "tổng, số hóa đơn, trung bình, theo ngày, món bán chạy")

# ---- C4 container
def c4():
    im, d = moi(1600, 830); f, fb = font(23), font(26, True)
    def hop(b, t, m, n): d.rounded_rectangle(b, 14, fill=n, outline=m, width=3); chu_giua(d, b, t, f)
    d.rounded_rectangle([330, 40, 1190, 790], 18, outline=XAM, width=3); d.text((350, 50), "Hệ thống quản lý nhà hàng", font=fb, fill=XAM)
    hop([30, 210, 260, 420], "Người dùng\n[Person]\nPhục vụ, Bếp,\nThu ngân,\nQuản lý", TIM, TIM_NHAT)
    hop([400, 110, 1120, 250], "Ứng dụng web\n[Container: React 18, Vite 4.5; nginx khi chạy Docker]\nHiện màn hình theo vai trò, gọi API", XANH, XANH_NHAT)
    hop([400, 380, 1120, 520], "Máy chủ API\n[Container: Java 21, Spring Boot 4.1]\nXác thực, phân quyền, quy tắc nghiệp vụ, chatbot", XANH, XANH_NHAT)
    hop([400, 640, 1120, 770], "Cơ sở dữ liệu\n[Container: MySQL 8; H2 khi chạy thử và kiểm thử]\n7 bảng", LUC, LUC_NHAT)
    hop([1340, 370, 1570, 530], "VNPay sandbox\n[Hệ thống ngoài]\nCổng thanh toán", CAM, CAM_NHAT)
    mui_ten(d, (260, 290), (400, 190)); nhan(d, 318, 180, "HTTP", f)
    mui_ten(d, (760, 250), (760, 380)); nhan(d, 760, 315, "JSON qua /api, mã phiên trong header Authorization", f)
    mui_ten(d, (760, 520), (760, 640)); nhan(d, 760, 580, "JDBC / JPA", f)
    mui_ten(d, (1340, 480), (1120, 480)); nhan(d, 1250, 505, "IPN", f)
    d.line([(1120, 180), (1455, 180)], fill=XAM, width=3); mui_ten(d, (1455, 180), (1455, 370)); nhan(d, 1390, 180, "chuyển hướng có chữ ký", f)
    luu(im, "sd_c4.png")
c4()

# ---- Bieu do hoat dong
def hd_ve(file, W, H, nut, canh, them=()):
    im, d = moi(W, H); f, fs = font(24), font(22); N = {}
    for k, kieu, x, y, t in nut: N[k] = (kieu, x, y, t)
    def bien(k, huong):
        kieu, x, y, _ = N[k]; w, h = {"o": (150, 38), "?": (150, 62), "*": (18, 18), "x": (22, 22)}[kieu]
        return {"d": (x, y+h), "t": (x, y-h), "p": (x+w, y), "l": (x-w, y)}[huong]
    for a, ha, b, hb, t in canh:
        p, q = bien(a, ha), bien(b, hb)
        if p[0] == q[0] or p[1] == q[1]: pts = [p, q]
        elif ha in "pl" and hb in "td": pts = [p, (q[0], p[1]), q]
        elif ha in "dt" and hb in "pl": pts = [p, (p[0], q[1]), q]
        else: m = (max(p[0], q[0])+45) if ha == "p" else (min(p[0], q[0])-45); pts = [p, (m, p[1]), (m, q[1]), q]
        if len(pts) > 2: d.line(pts[:-1], fill=XAM, width=3)
        mui_ten(d, pts[-2], pts[-1])
        if t:
            s = pts[1]; nhan(d, p[0]+(38 if ha == "p" else -38 if ha == "l" else 0), p[1]+(0 if ha in "pl" else 22), t, fs, CAM)
    for pts, v, t in them: d.line(pts[:-1], fill=XAM, width=3); mui_ten(d, pts[-2], pts[-1]); nhan(d, *v, t, fs, CAM)
    for k, (kieu, x, y, t) in N.items():
        if kieu == "o": d.rounded_rectangle([x-150, y-38, x+150, y+38], 26, fill=XANH_NHAT, outline=XANH, width=3); chu_giua(d, (x-150, y-38, x+150, y+38), t, f)
        elif kieu == "?": d.polygon([(x, y-62), (x+150, y), (x, y+62), (x-150, y)], fill=CAM_NHAT, outline=CAM); chu_giua(d, (x-150, y-62, x+150, y+62), t, font(22))
        elif kieu == "*": d.ellipse([x-18, y-18, x+18, y+18], fill=DEN)
        else: d.ellipse([x-22, y-22, x+22, y+22], outline=DEN, width=3); d.ellipse([x-13, y-13, x+13, y+13], fill=DEN)
    luu(im, file)
hd_ve("hd_goi_mon.png", 1560, 640, [("s","*",60,90,""),("a","o",270,90,"Phục vụ: chọn bàn"),("b","?",640,90,"Bàn trống?"),("c","o",1000,90,"Mở bàn,\ntạo hóa đơn"),
    ("e","o",1370,90,"Chọn món, số lượng,\nghi chú"),("g","?",1370,280,"Món còn bán,\nSL 1–50?"),("h","o",960,280,"Báo lý do từ chối"),("hx","x",960,362,""),("i","o",1370,450,"Lưu món,\ntrạng thái Chờ làm"),
    ("j","o",1000,450,"Bếp: bắt đầu làm"),("k","o",640,450,"Bếp: báo xong"),("l","?",270,450,"Khách gọi thêm?"),("z","x",270,595,"")],
    [("s","p","a","l",""),("a","p","b","l",""),("b","p","c","l","có"),("b","d","h","l","không"),("c","p","e","l",""),("e","d","g","t",""),("g","l","h","p","không"),("g","d","i","t","có"),("h","d","hx","t",""),
     ("i","l","j","p",""),("j","l","k","p",""),("k","l","l","p",""),("l","d","z","t","không")], [([(270,388),(270,195),(1185,195),(1185,98)], (270,300), "có")])
hd_ve("hd_thanh_toan.png", 1560, 700, [("s","*",60,90,""),("a","o",270,90,"Thu ngân: chọn bàn,\nbấm Thanh toán"),("b","o",640,90,"Nhập giảm giá,\nhình thức"),("c","?",1010,90,"Giảm 0–50%,\nbếp xong hết?"),
    ("d","?",1350,90,"Trả qua\nVNPay?"),("e","o",1010,255,"Báo lý do từ chối"),("ex","x",800,255,""),("h","o",1350,450,"Khách trả tiền\ntrên trang VNPay"),("i","?",1010,450,"Đúng chữ ký,\nđúng tiền?"),
    ("j","o",640,450,"Ghi nhận hóa đơn,\ntrả bàn về Trống"),("k","o",270,450,"In hóa đơn"),("z","x",270,595,""),("m","o",1010,620,"Giữ hóa đơn\nchờ thanh toán"),("mx","x",800,620,"")],
    [("s","p","a","l",""),("a","p","b","l",""),("b","p","c","l",""),("c","p","d","l","có"),("c","d","e","t","không"),("e","l","ex","p",""),
     ("h","l","i","p",""),("i","l","j","p","có"),("i","d","m","t","không"),("j","l","k","p",""),("k","d","z","t",""),("m","l","mx","p","")],
    [([(1500,90),(1535,90),(1535,450),(1500,450)], (1535,260), "có"), ([(1350,152),(1350,350),(640,350),(640,412)], (1350,240), "không")])

def lop():
    im, d = moi(1700, 900); fh, f, fb = font(25, True), font(21), font(24, True)
    def L(x, y, w, ten, tts, ham, m=XANH):
        h = 44+27*len(tts)+12+27*len(ham)+10; d.rectangle([x, y, x+w, y+h], outline=m, width=3, fill="white"); d.rectangle([x, y, x+w, y+42], fill=m); chu_giua(d, (x, y, x+w, y+42), ten, fh, "white")
        yy = y+48
        for t in tts: d.text((x+12, yy), t, font=f, fill=DEN); yy += 27
        d.line([x, yy+4, x+w, yy+4], fill=m, width=2); yy += 10
        for t in ham: d.text((x+12, yy), t, font=f, fill=XAM); yy += 27
        return x, y, x+w, y+h
    kv = L(40, 60, 330, "KhuVuc", ["maKV", "tenKV"], ["themBan()"]); b = L(40, 400, 330, "Ban", ["maBan", "tenBan", "soGhe", "trangThai"], ["moBan()", "traBan()"])
    h = L(620, 320, 400, "HoaDon", ["maHD", "gioVao, gioRa", "trangThai", "giamGiaPhanTram", "tongTien", "hinhThucThanhToan"], ["tinhTamTinh()", "thanhToan()", "huy()"])
    c = L(1270, 360, 390, "ChiTietHoaDon", ["tenMon, donGia (lúc gọi)", "soLuong", "ghiChu", "trangThaiBep"], ["thanhTien()", "chuyenTrangThai()"])
    m = L(1270, 700, 390, "MonAn", ["maMon, tenMon", "donGia, conBan"], ["ngungBan()"], LUC); g = L(620, 700, 400, "GiaoDichVnPay", ["maGiaoDich, soTien", "trangThai, nganHang"], ["kiemChuKy()"], CAM)
    n = L(620, 30, 400, "NhanVien", ["tenDangNhap, hoTen", "vaiTro, hoatDong"], ["dangNhap()"], TIM)
    def noi(p, q, a, z, t):
        d.line([p, q], fill=XAM, width=3)
        if p[0] == q[0]: d.text((p[0]+10, p[1]+4), a, font=fb, fill=CAM); d.text((q[0]+10, q[1]-32), z, font=fb, fill=CAM); d.text((p[0]-14-d.textlength(t, font=f), (p[1]+q[1])/2-12), t, font=f, fill=XAM)
        else: d.text((p[0]+8, p[1]-32), a, font=fb, fill=CAM); d.text((q[0]-14-d.textlength(z, font=fb), q[1]-32), z, font=fb, fill=CAM); nhan(d, (p[0]+q[0])/2, p[1]+18, t, f, XAM)
    noi((205, kv[3]), (205, b[1]), "1", "0..*", "chứa"); noi((b[2], 490), (h[0], 490), "1", "0..*", "có lượt phục vụ")
    noi((h[2], 480), (c[0], 480), "1", "0..*", "gồm"); d.polygon([(h[2], 480), (h[2]+16, 471), (h[2]+32, 480), (h[2]+16, 489)], fill=DEN)
    noi((1465, c[3]), (1465, m[1]), "0..*", "1", "là món"); noi((820, h[3]), (820, g[1]), "1", "0..*", "được trả qua"); noi((820, n[3]), (820, h[1]), "1..2", "0..*", "mở, thu tiền")
    luu(im, "sd_lop.png")
lop()

def man_hinh():
    im, d = moi(1600, 640); f, fb = font(22), font(23, True)
    N = {"MH-01": ("Đăng nhập", 150, 300), "MH-02": ("Tổng quan", 520, 70), "MH-03": ("Sơ đồ bàn", 520, 200), "MH-05": ("Bếp", 520, 330), "MH-08": ("Báo cáo", 520, 460), "MH-09…11": ("Quản lý bàn,\nthực đơn, nhân viên", 520, 580),
         "MH-04": ("Gọi món", 900, 200), "MH-06": ("Thanh toán", 1220, 200), "VNPay": ("Trang VNPay", 1220, 370), "MH-07": ("Kết quả VNPay", 900, 370), "MH-12": ("Chatbot", 1220, 530), "MH-13": ("Thông báo", 900, 530)}
    def n(a, b, t="", ha="p", hb="l"):
        P_ = {"p": lambda k: (N[k][1]+125, N[k][2]), "l": lambda k: (N[k][1]-125, N[k][2]), "d": lambda k: (N[k][1], N[k][2]+44), "t": lambda k: (N[k][1], N[k][2]-44)}
        mui_ten(d, P_[ha](a), P_[hb](b)); p, q = P_[ha](a), P_[hb](b)
        if t: nhan(d, (p[0]+q[0])/2, (p[1]+q[1])/2, t, font(20), CAM)
    for k in ("MH-02", "MH-03", "MH-05", "MH-08", "MH-09…11"): n("MH-01", k)
    n("MH-03", "MH-04"); n("MH-04", "MH-06"); n("MH-06", "VNPay", "VNPay", "d", "t"); n("VNPay", "MH-07", "", "l", "p"); n("MH-07", "MH-03", "", "l", "p") if False else mui_ten(d, (775, 370), (620, 246))
    for k, (t, x, y) in N.items():
        ng = k == "VNPay"; d.rounded_rectangle([x-125, y-44, x+125, y+44], 10, fill=CAM_NHAT if ng else XANH_NHAT, outline=CAM if ng else XANH, width=3)
        chu_giua(d, (x-125, y-44, x+125, y+44), t if ng else k+"\n"+t, f if "\n" not in t else font(19))
    d.text((775, 595), "MH-12 và MH-13 mở được từ mọi màn hình sau khi đăng nhập", font=font(21), fill=XAM); luu(im, "sd_man_hinh.png")
man_hinh()

# ---- Wireframe
X1, X2, X3 = (60, 60, 60), (150, 150, 150), (238, 238, 238)
def khung(t, H=600):
    im, d = moi(1500, H); d.rectangle([4, 4, 1495, H-5], outline=X1, width=3); d.rectangle([4, 4, 1495, 56], fill=X3, outline=X1, width=3); d.text((24, 16), t, font=font(24, True), fill=X1); d.text((1130, 18), "Họ tên · Vai trò | Đăng xuất", font=font(21), fill=X1); return im, d
def o(d, b, t="", dam=False, nen="white", f=22, trai=False):
    d.rectangle(b, outline=X1 if not dam else DEN, width=2, fill=X2 if dam else nen)
    if trai: d.text((b[0]+12, (b[1]+b[3])/2-13), t, font=font(f), fill=X1)
    else: chu_giua(d, b, t, font(f, dam), DEN)
def menu(d, H, chon):
    d.line([230, 56, 230, H-5], fill=X1, width=2)
    for i, t in enumerate(("Tổng quan", "Sơ đồ bàn", "Bếp", "Báo cáo", "Quản lý bàn", "Thực đơn", "Nhân viên")):
        y = 80+i*56; o(d, [18, y, 212, y+42], t, nen=X2 if t == chon else "white", f=20)
def wf_so_do():
    im, d = khung("MH-03  Sơ đồ bàn"); menu(d, 600, "Sơ đồ bàn"); d.text((260, 74), "□ Trống     ■ Có khách", font=font(21), fill=X1)
    for r, (kv, bs) in enumerate((("Tầng trệt", ["Bàn 1", "Bàn 2", "Bàn 3", "Bàn 4"]), ("Sân vườn", ["Bàn 7", "Bàn 8", "Bàn 9", "Bàn 10"]))):
        y = 118+r*230; d.text((260, y), kv, font=font(24, True), fill=X1)
        for i, b in enumerate(bs): ck = (r, i) in ((0, 0), (1, 2)); o(d, [260+i*178, y+40, 420+i*178, y+180], b+(["\n4 ghế", "\n6 ghế"][r])+(["\n230.000 đ\n2 món chờ", "\n120.000 đ\n1 món chờ"][r] if ck else ""), nen=X2 if ck else "white", f=21)
    o(d, [990, 80, 1475, 575], "", nen=X3); d.text((1015, 100), "Khung chi tiết bàn", font=font(24, True), fill=X1); d.text((1015, 145), "Bàn 2 · Tầng trệt · 4 ghế · đang trống", font=font(21), fill=X1); o(d, [1015, 195, 1450, 250], "+ Mở bàn", True)
    luu(im, "wf_so_do.png")
def wf_goi_mon():
    im, d = khung("MH-04  Gọi món (khung bên phải của Sơ đồ bàn)", 620); f = font(21)
    d.text((40, 76), "Bàn 1 — HĐ #1 · mở lúc 18:05 · Lê Văn Phục", font=font(23, True), fill=X1); o(d, [1300, 72, 1460, 106], "Có khách", nen=X3, f=20)
    for x, t in ((40, "Món"), (860, "SL"), (40, "Ghi chú")): d.text((x, 120 if t != "Ghi chú" else 206), t, font=f, fill=X1)
    o(d, [40, 148, 830, 194], "-- Chọn món --                                                       ▼", trai=True); o(d, [860, 148, 1120, 194], "−      1      +"); o(d, [40, 234, 1120, 280], "VD: ít cay", trai=True); o(d, [1150, 148, 1460, 280], "Gọi món", True, f=24)
    cot = [40, 560, 680, 920, 1200, 1460]
    for r, h in enumerate((("Món", "SL", "Thành tiền", "Bếp", ""), ("Phở bò (Ít hành)", "2", "110.000 đ", "Đang làm", ""), ("Bò lúc lắc", "1", "120.000 đ", "Chờ làm", "Xóa"), ("Tạm tính", "", "230.000 đ", "", ""))):
        for c, t in enumerate(h): o(d, [cot[c], 306+r*50, cot[c+1], 356+r*50], t, nen=X3 if r in (0, 3) else "white", dam=t == "Xóa")
    o(d, [880, 540, 1160, 594], "Hủy mở bàn"); o(d, [1180, 540, 1460, 594], "Thanh toán", True); d.text((40, 555), "Hủy mở bàn chỉ hiện khi chưa có món; Thanh toán chỉ hiện với Thu ngân, Quản lý", font=font(19), fill=XAM)
    luu(im, "wf_goi_mon.png")
def wf_thanh_toan():
    im, d = khung("MH-06  Thanh toán (hộp thoại)", 580); f = font(22)
    d.text((40, 76), "Nhà hàng Nhóm 10 · Bàn 1 · HĐ #1", font=font(23, True), fill=X1); o(d, [1410, 70, 1460, 110], "×")
    cot = [40, 380, 460, 620, 800]
    for r, h in enumerate((("Món", "SL", "Đơn giá", "Thành tiền"), ("Phở bò", "2", "55.000", "110.000"), ("Bò lúc lắc", "1", "120.000", "120.000"))):
        for c, t in enumerate(h): o(d, [cot[c], 126+r*48, cot[c+1], 174+r*48], t, nen=X3 if r == 0 else "white", f=21)
    for r, (a, b) in enumerate((("Tạm tính", "230.000 đ"), ("Giảm giá (10%)", "− 23.000 đ"), ("VAT (8%)", "16.560 đ"), ("Tổng cộng", "223.560 đ"))): o(d, [40, 300+r*46, 520, 346+r*46], a, trai=True, nen=X3 if r == 3 else "white"); o(d, [520, 300+r*46, 800, 346+r*46], b, nen=X3 if r == 3 else "white")
    d.text((860, 126), "Giảm giá (%)", font=f, fill=X1); o(d, [860, 156, 1460, 204], "10", trai=True); d.text((860, 224), "Hình thức", font=f, fill=X1); o(d, [860, 254, 1460, 302], "Tiền mặt                                             ▼", trai=True)
    o(d, [860, 330, 1460, 400], "(!) Còn 2 món bếp chưa làm xong,\nchưa thanh toán được", nen=X3, f=21); o(d, [860, 440, 1130, 496], "Hủy"); o(d, [1150, 440, 1460, 496], "Xác nhận thanh toán", True, f=21); d.text((40, 525), "Sau khi xác nhận: hai nút đổi thành In hóa đơn và Xong", font=font(20), fill=XAM); luu(im, "wf_thanh_toan.png")
def wf_bao_cao():
    im, d = khung("MH-08  Báo cáo doanh thu"); menu(d, 600, "Báo cáo")
    for i, t in enumerate(("7 ngày", "30 ngày", "Tùy chọn")): o(d, [260+i*130, 78, 385+i*130, 122], t, nen=X2 if i == 0 else "white", f=20)
    o(d, [700, 78, 910, 122], "Từ ngày", trai=True, f=20); o(d, [930, 78, 1140, 122], "Đến ngày", trai=True, f=20); o(d, [1165, 78, 1340, 122], "Xem báo cáo", True, f=21)
    for i, t in enumerate(("Tổng doanh thu", "Số hóa đơn", "Trung bình / hóa đơn")): o(d, [260+i*410, 140, 655+i*410, 215], t, nen=X3)
    o(d, [260, 232, 1475, 400]); d.text((280, 240), "Doanh thu theo ngày", font=font(21, True), fill=X1)
    diem = [(330+i*170, 390-h) for i, h in enumerate((60, 95, 40, 110, 75, 0, 85))]; d.polygon([(330, 390)]+diem+[(1350, 390)], fill=X3); d.line(diem, fill=X1, width=3)
    for x, y in diem: d.ellipse([x-5, y-5, x+5, y+5], fill=X1)
    o(d, [260, 416, 860, 585]); d.text((280, 424), "Chi tiết theo ngày", font=font(21, True), fill=X1); d.text((280, 465), "Ngày  |  Số hóa đơn  |  Doanh thu", font=font(20), fill=X1)
    o(d, [880, 416, 1475, 585]); d.text((900, 424), "Món bán chạy", font=font(21, True), fill=X1); d.text((900, 465), "#  |  Món  |  Số phần  |  Doanh thu", font=font(20), fill=X1); luu(im, "wf_bao_cao.png")
def wf_thong_bao():
    im, d = khung("MH-13  Thông báo", 300)
    o(d, [60, 90, 720, 160], "✓  Đã gửi món xuống bếp".replace("✓", "(v)"), nen="white", trai=True); d.text((60, 175), "Thành công: tự ẩn sau vài giây", font=font(20), fill=XAM)
    o(d, [780, 90, 1440, 160], "(!)  Bàn 1 đang có khách", nen=X3, trai=True); d.text((780, 175), "Lỗi: ghi rõ lý do máy chủ trả về", font=font(20), fill=XAM)
    o(d, [60, 215, 720, 275], "Hủy mở bàn này?        [ Hủy ]   [ OK ]", trai=True); d.text((780, 232), "Xác nhận trước thao tác không hoàn tác được", font=font(20), fill=XAM); luu(im, "wf_thong_bao.png")
wf_so_do(); wf_goi_mon(); wf_thanh_toan(); wf_bao_cao(); wf_thong_bao()

def mau_bieu():
    im, d = moi(1600, 640); f, fb = font(20), font(24, True)
    def to(x, t, dong): d.rectangle([x, 20, x+500, 620], outline=X1, width=3); chu_giua(d, (x, 36, x+500, 70), t, fb); [d.text((x+20, y), s, font=f, fill=X1) for y, s in dong]
    def luoi(x, cot, y, hang, tieu, dl):
        for r in range(hang+1):
            for c in range(len(cot)-1): d.rectangle([x+cot[c], y+r*38, x+cot[c+1], y+38+r*38], outline=X2, width=2); t = (tieu if r == 0 else dl[r-1] if r <= len(dl) else [""]*9)[c]; d.text((x+cot[c]+6, y+8+r*38), t, font=font(18, r == 0), fill=X1)
    to(20, "MB1. PHIẾU GỌI MÓN", [(84, "Bàn: ....5....   Giờ: ..18:05.."), (114, "Người ghi: ................"), (560, "Liên 1: bếp    Liên 2: thu ngân")]); luoi(20, [20, 60, 270, 330, 480], 154, 8, ("#", "Tên món", "SL", "Ghi chú"), [("1", "Phở bò", "2", "ít hành"), ("2", "Bò lúc lắc", "1", ""), ("3", "Trà đá", "3", "")])
    to(550, "MB2. HÓA ĐƠN BÁN LẺ", [(84, "Số: ........  Ngày: ../../...."), (114, "Bàn: ........"), (470, "Cộng: ....................."), (500, "Giảm giá: ................."), (530, "Thuế GTGT 8%: ............."), (560, "Tổng thanh toán: ..........")]); luoi(550, [20, 220, 270, 370, 480], 154, 7, ("Tên món", "SL", "Đơn giá", "T.tiền"), [("Phở bò", "2", "55.000", "110.000"), ("Bò lúc lắc", "1", "120.000", "120.000")])
    to(1080, "MB3. SỔ DOANH THU NGÀY", [(84, "Tháng: ..../......"), (560, "Người cộng sổ: ............")]); luoi(1080, [20, 120, 240, 370, 480], 134, 10, ("Ngày", "Số HĐ", "Doanh thu", "Ký"), [("..../....", "", "", "")]); luu(im, "mau_bieu.png")
mau_bieu()
