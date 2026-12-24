# -*- coding: utf-8 -*-
# Chay cac test case cua bao cao tren mot backend rieng (H2, cong 8099), ghi ket qua thuc te va do thoi gian.
import json, sys, time, subprocess, urllib.request, urllib.error, threading, datetime, os
JAR, OUT = sys.argv[1], sys.argv[2]
G = "http://localhost:8099/api"
tmp = os.path.join(os.path.dirname(os.path.dirname(JAR)), "tmp")
srv = subprocess.Popen(["java", f"-Djava.io.tmpdir={tmp}", f"-Djdk.net.unixdomain.tmpdir={tmp}", "-jar", JAR,
    "--server.port=8099", "--vnpay.tmn-code=", "--vnpay.hash-secret=", "--spring.datasource.url=jdbc:h2:mem:do;DB_CLOSE_DELAY=-1"],
    stdout=open(os.path.join(tmp, "log.txt"), "w"), stderr=subprocess.STDOUT)
def goi(m, p, body=None, tk=None):
    h = {"Content-Type": "application/json"}
    if tk: h["Authorization"] = "Bearer " + tk
    r = urllib.request.Request(G + p, method=m, headers=h, data=json.dumps(body).encode() if body is not None else None)
    try:
        with urllib.request.urlopen(r, timeout=10) as f: s, t = f.status, f.read()
    except urllib.error.HTTPError as e: s, t = e.code, e.read()
    try: return s, json.loads(t or b"null")
    except ValueError: return s, t.decode("utf-8", "replace")
def msg(j):
    if isinstance(j, dict): return j.get("thongBao") or j.get("message") or j.get("loi") or json.dumps(j, ensure_ascii=False)[:160]
    return str(j)[:160]
kq = []
def tc(ma, dat, s, ghi): kq.append(dict(ma=ma, dat=bool(dat), http=s, ghi=ghi)); print(ma, "DAT " if dat else "HONG", s, ghi)
try:
    for _ in range(80):
        try:
            if goi("GET", "/health")[0] == 200: break
        except OSError: time.sleep(0.5)
    MK = "123456"; tk = {}
    for u in ("quanly", "thungan", "phucvu", "bep"):
        s, j = goi("POST", "/auth/login", dict(tenDangNhap=u, matKhau=MK)); tk[u] = j["token"]
        if u == "quanly": tc("AUTH-01", s == 200, s, "cap token"); print(j.keys())
    Q, T, V, K = tk["quanly"], tk["thungan"], tk["phucvu"], tk["bep"]
    s, j = goi("POST", "/auth/login", dict(tenDangNhap="quanly", matKhau="sai-mat-khau")); tc("AUTH-02", s == 401, s, msg(j))
    s, j = goi("GET", "/so-do-ban"); tc("AUTH-03", s == 401, s, msg(j))
    s, j = goi("GET", "/bao-cao/doanh-thu?tuNgay=2026-12-24&denNgay=2026-12-24", tk=V); tc("AUTH-04", s == 403, s, msg(j))
    s, sd = goi("GET", "/so-do-ban", tk=V); tc("BAN-01", s == 200 and len(sd) == 12, s, f"{len(sd)} ban"); print(sd[0])
    ban = {b["tenBan"]: b["maBan"] for b in sd}
    s, m = goi("GET", "/mon-an", tk=V); mon = {x["tenMon"]: x["maMon"] for x in m}; print(mon)
    s, h = goi("POST", f"/ban/{ban['Bàn 1']}/mo-ban", tk=V); hd = h["maHD"]; tc("BAN-02", s in (200, 201), s, "HD trang thai " + str(h.get("trangThai")))
    s, j = goi("POST", f"/ban/{ban['Bàn 1']}/mo-ban", tk=V); tc("BAN-03", s == 409, s, msg(j))
    s, h = goi("POST", f"/hoa-don/{hd}/mon", dict(maMon=mon["Phở bò"], soLuong=2, ghiChu="Ít hành"), V); tc("GM-01", s in (200, 201) and h["tamTinh"] == 110000, s, f"tam tinh {h['tamTinh']}")
    ct1 = h["chiTiet"][0]["id"]
    s, tat = goi("GET", "/mon-an/tat-ca", tk=Q); lau = [x for x in tat if x["tenMon"] == "Lẩu thái"][0]["maMon"]
    s, j = goi("POST", f"/hoa-don/{hd}/mon", dict(maMon=lau, soLuong=1), V); tc("GM-02", s == 400, s, msg(j))
    s, j = goi("POST", f"/hoa-don/{hd}/mon", dict(maMon=mon["Phở bò"], soLuong=51), V); tc("GM-03", s == 400, s, msg(j))
    s, j = goi("DELETE", f"/hoa-don/{hd}", tk=V); tc("GM-04", s == 409, s, msg(j))
    s, h = goi("POST", f"/hoa-don/{hd}/mon", dict(maMon=mon["Bò lúc lắc"], soLuong=1), V); ct2 = h["chiTiet"][1]["id"]
    s, h = goi("POST", f"/hoa-don/{hd}/mon", dict(maMon=mon["Trà đá"], soLuong=1), V); ct3 = h["chiTiet"][2]["id"]
    s, h = goi("DELETE", f"/hoa-don/{hd}/mon/{ct3}", tk=V); tc("GM-05", s == 200 and h["tamTinh"] == 230000, s, f"tam tinh {h['tamTinh']}")
    s, j = goi("GET", "/bep/mon-cho", tk=K); tc("BEP-01", s == 200 and [x["tenMon"] for x in j] == ["Phở bò", "Bò lúc lắc"], s, " > ".join(x["tenMon"] for x in j))
    s, j = goi("PUT", f"/bep/mon/{ct1}/trang-thai", dict(trangThai="DANG_LAM"), K); tc("BEP-02", s == 200, s, str(j.get("trangThaiBep") or j.get("trangThai")))
    s, j = goi("DELETE", f"/hoa-don/{hd}/mon/{ct1}", tk=V); tc("GM-06", s == 409, s, msg(j))
    s, j = goi("PUT", f"/bep/mon/{ct1}/trang-thai", dict(trangThai="CHO_LAM"), K); tc("BEP-03", s == 400, s, msg(j))
    s, j = goi("POST", f"/hoa-don/{hd}/thanh-toan", dict(giamGiaPhanTram=0, hinhThuc="TIEN_MAT"), T); tc("TT-01", s == 409, s, msg(j))
    for c in (ct1, ct2): goi("PUT", f"/bep/mon/{c}/trang-thai", dict(trangThai="DA_XONG"), K)
    s, j = goi("GET", f"/hoa-don/{hd}/tam-tinh?giamGia=10", tk=T); tc("TT-02", (j["tienGiam"], j["tienVat"], j["tongTien"]) == (23000, 16560, 223560), s, f"giam {j['tienGiam']}, VAT {j['tienVat']}, tong {j['tongTien']}")
    s, j = goi("GET", f"/hoa-don/{hd}/tam-tinh?giamGia=60", tk=T); tc("TT-03", s == 400, s, msg(j))
    s, j = goi("POST", f"/hoa-don/{hd}/thanh-toan", dict(giamGiaPhanTram=10, hinhThuc="TIEN_MAT"), V); tc("TT-04", s == 403, s, msg(j))
    s, j = goi("POST", f"/hoa-don/{hd}/thanh-toan", dict(giamGiaPhanTram=10, hinhThuc="TIEN_MAT"), T)
    s2, sd = goi("GET", "/so-do-ban", tk=V); tt = [b["trangThai"] for b in sd if b["tenBan"] == "Bàn 1"][0]
    tc("TT-05", s == 200 and j["tongTien"] == 223560 and tt == "TRONG", s, f"tong {j['tongTien']}, ban {tt}")
    s, j = goi("POST", f"/hoa-don/{hd}/thanh-toan", dict(giamGiaPhanTram=10, hinhThuc="TIEN_MAT"), T); tc("TT-06", s == 409, s, msg(j))
    d = datetime.date.today().isoformat()
    s, j = goi("GET", f"/bao-cao/doanh-thu?tuNgay={d}&denNgay={d}", tk=Q); tc("BC-01", s == 200 and j["tongDoanhThu"] == 223560 and j["soHoaDon"] == 1, s, f"{j['soHoaDon']} HD, {j['tongDoanhThu']}; ban chay: {j['monBanChay'][0]['tenMon']}")
    s, j = goi("GET", f"/bao-cao/doanh-thu?tuNgay={d}&denNgay=2026-12-01", tk=Q); tc("BC-02", s == 400, s, msg(j))
    s, kv = goi("GET", "/khu-vuc", tk=Q); s, j = goi("DELETE", f"/khu-vuc/{kv[0]['maKV']}", tk=Q); tc("DM-01", s == 409, s, msg(j))
    s, j = goi("POST", "/mon-an", dict(tenMon="phở BÒ", donGia=60000, conBan=True), Q); tc("DM-02", s == 400, s, msg(j))
    s, nv = goi("GET", "/nhan-vien", tk=Q); idq = [x["maNV"] for x in nv if x["tenDangNhap"] == "quanly"][0]; idv = [x["maNV"] for x in nv if x["tenDangNhap"] == "phucvu"][0]
    tc("NV-00", "matKhauHash" not in json.dumps(nv), s, "khong lo matKhauHash")
    s, j = goi("PUT", f"/nhan-vien/{idq}", dict(hoTen="Nguyễn Văn Quản", vaiTro="QUAN_LY", hoatDong=False), Q); tc("DM-03", s == 409, s, msg(j))
    s, j = goi("PUT", f"/nhan-vien/{idv}", dict(hoTen="Lê Văn Phục", vaiTro="PHUC_VU", hoatDong=False), Q)
    s1, _ = goi("GET", "/so-do-ban", tk=V); s2, j = goi("POST", "/auth/login", dict(tenDangNhap="phucvu", matKhau=MK)); tc("DM-04", s1 == 401 and s2 == 403, s2, f"phien cu {s1}; " + msg(j))
    s, j = goi("POST", "/chatbot", dict(cauHoi="giá phở bò", noiDung="giá phở bò", tinNhan="giá phở bò"), T); tc("CB-01", s == 200, s, msg(j))
    s, j = goi("POST", f"/hoa-don/{hd}/vnpay?giamGia=0", tk=T); tc("VNP-01", s == 503, s, msg(j))
    # Do thoi gian: 10 nguoi dong thoi, moi nguoi 40 vong (xem so do + goi mon)
    s, h = goi("POST", f"/ban/{ban['Bàn 2']}/mo-ban", tk=Q); h2 = h["maHD"]
    hds = [h2] + [goi("POST", f"/ban/{ban[f'Bàn {i}']}/mo-ban", tk=Q)[1]["maHD"] for i in range(3, 11)] + [goi("POST", f"/ban/{ban['VIP 1']}/mo-ban", tk=Q)[1]["maHD"]]
    do = {"so-do-ban": [], "goi-mon": []}; loi = []
    def nguoi(h):
        for _ in range(40):
            for ten, a in (("so-do-ban", ("GET", "/so-do-ban", None, Q)), ("goi-mon", ("POST", f"/hoa-don/{h}/mon", dict(maMon=mon["Trà đá"], soLuong=1), Q))):
                t0 = time.perf_counter(); s, _ = goi(*a); do[ten].append((time.perf_counter() - t0) * 1000)
                if s >= 400: loi.append(s)
    th = [threading.Thread(target=nguoi, args=(h,)) for h in hds]; [t.start() for t in th]; [t.join() for t in th]
    tg = {}
    for k, v in do.items(): v.sort(); tg[k] = dict(n=len(v), tb=round(sum(v) / len(v), 1), p95=round(v[int(len(v) * .95) - 1], 1), max=round(v[-1], 1))
    print("THOI GIAN", tg, "loi:", len(loi))
    json.dump(dict(ngay=str(datetime.datetime.now()), tc=kq, thoigian=tg, loi=len(loi)), open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
finally:
    srv.terminate()
