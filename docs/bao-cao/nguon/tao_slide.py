# -*- coding: utf-8 -*-
# Sinh file thuyet trinh do an CNPM Nhom 10 (python-pptx, 16:9). So do ve bang hinh PowerPoint, sua duoc.
import io, math, os, sys
from PIL import Image
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.dml import MSO_LINE
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml import parse_xml
from pptx.util import Cm, Pt

GOC = os.path.dirname(os.path.abspath(__file__)); ANH = os.path.join(GOC, "anh"); OUT = sys.argv[1]
def rgb(h): return RGBColor.from_string(h)
NEN, CHU, MO, KE = rgb("FFFFFF"), rgb("1C1917"), rgb("6B645E"), rgb("DDD8D3")
TOI, SANG, MOT = rgb("14120E"), rgb("FAFAF9"), rgb("B8AFA6")        # nen toi lay theo giao dien phan mem
CAM, CAMD, CAMN = rgb("FF9F29"), rgb("B45309"), rgb("FFF3E0")
XN, LUC = rgb("F5F3F0"), rgb("047857")
FONT, FDAM = "Segoe UI", "Segoe UI Semibold"
G, T, P_ = PP_ALIGN.CENTER, PP_ALIGN.LEFT, PP_ALIGN.RIGHT
A = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'

prs = Presentation(); prs.slide_width, prs.slide_height = Cm(33.867), Cm(19.05)
LAY = prs.slide_layouts[5]                                            # Title Only
for ph in list(LAY.placeholders):
    if ph.placeholder_format.type is not None and ph.placeholder_format.idx == 0:
        ph.left, ph.top, ph.width, ph.height = Cm(1.6), Cm(.9), Cm(30.6), Cm(1.6)
    else: ph._element.getparent().remove(ph._element)

def viet(p, text, size, dam=False, mau=CHU):
    r = p.add_run(); r.text = text; r.font.size = Pt(size); r.font.name = FDAM if dam else FONT; r.font.color.rgb = mau; return r
def chu(s, x, y, w, h, text, size=16, dam=False, mau=CHU, canh=T, neo=MSO_ANCHOR.TOP, nen=None, gian=0):
    tb = s.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h)); tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = neo
    tf.margin_left = tf.margin_right = Cm(.1); tf.margin_top = tf.margin_bottom = Cm(.03)
    if nen is not None: tb.fill.solid(); tb.fill.fore_color.rgb = nen
    for i, ln in enumerate(text if isinstance(text, list) else [text]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = canh
        if gian: p.space_after = Pt(gian)
        if isinstance(ln, tuple): viet(p, ln[0], size, True, mau); viet(p, ln[1], size, dam, mau)
        else: viet(p, ln, size, dam, mau)
    return tb
def gach(s, x, y, w, h, ds, size=18, gian=9, mau=CHU):
    tb = chu(s, x, y, w, h, ds, size, mau=mau, gian=gian)
    for p in tb.text_frame.paragraphs:
        pp = p._p.get_or_add_pPr(); pp.set("marL", "270000"); pp.set("indent", "-270000")
        for t in (f'<a:buClr {A}><a:srgbClr val="FF9F29"/></a:buClr>', f'<a:buFont {A} typeface="Arial"/>', f'<a:buChar {A} char="•"/>'): pp.append(parse_xml(t))
    return tb
def ke(s, x1, y1, x2, y2, mau=KE, day=1, ten=False, hai=False, dut=False, dau="triangle"):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Cm(x1), Cm(y1), Cm(x2), Cm(y2)); c.line.color.rgb = mau; c.line.width = Pt(day)
    st = c._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
    if st is not None: c._element.remove(st)
    if dut: c.line.dash_style = MSO_LINE.DASH
    ln = c.line._get_or_add_ln()
    if hai: ln.append(parse_xml(f'<a:headEnd {A} type="{dau}" w="med" len="med"/>'))
    if ten: ln.append(parse_xml(f'<a:tailEnd {A} type="{dau}" w="med" len="med"/>'))
    return c
def hinh(s, kieu, cx, cy, w, h, text="", size=13, dam=False, nen=NEN, vien=CHU, mau=CHU, day=1.25):
    o = s.shapes.add_shape(kieu, Cm(cx-w/2), Cm(cy-h/2), Cm(w), Cm(h)); o.shadow.inherit = False
    o.fill.solid(); o.fill.fore_color.rgb = nen
    if vien is None: o.line.fill.background()
    else: o.line.color.rgb = vien; o.line.width = Pt(day)
    tf = o.text_frame; tf.word_wrap = kieu != MSO_SHAPE.OVAL; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Cm(.1); tf.margin_top = tf.margin_bottom = 0
    for i, ln in enumerate(text.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = G; viet(p, ln, size, dam or (i == 0 and "\n" in text and dam is None), mau)
    return o
CN, EL, BO = MSO_SHAPE.RECTANGLE, MSO_SHAPE.OVAL, MSO_SHAPE.ROUNDED_RECTANGLE
def bien_el(cx, cy, w, h, tx, ty):
    a = math.atan2((ty-cy)/(h/2), (tx-cx)/(w/2)); return cx+w/2*math.cos(a), cy+h/2*math.sin(a)
def bang(s, x, y, cot, rows, size=15, cao=1.2, nhan=(), dam_cot=(), dau_cao=.95, phai=()):
    gf = s.shapes.add_table(len(rows), len(cot), Cm(x), Cm(y), Cm(sum(cot)), Cm(dau_cao+cao*(len(rows)-1))); t = gf.table
    tp = t._tbl.tblPr; tp.set("firstRow", "1"); tp.set("bandRow", "0")
    for e in tp.findall('{http://schemas.openxmlformats.org/drawingml/2006/main}tableStyleId'): e.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
    for i, c in enumerate(cot): t.columns[i].width = Cm(c)
    for r, row in enumerate(rows):
        t.rows[r].height = Cm(dau_cao if r == 0 else cao)
        for c, v in enumerate(row):
            o = t.cell(r, c); o.vertical_anchor = MSO_ANCHOR.MIDDLE; o.margin_left = Cm(0.12); o.margin_right = Cm(.25); o.margin_top = o.margin_bottom = Cm(.05)
            p = o.text_frame.paragraphs[0]; p.alignment = P_ if c in phai else T; viet(p, str(v), 13 if r == 0 else size, r > 0 and (c in dam_cot or r in nhan), MO if r == 0 else (CAMD if r in nhan else CHU))
            pr = o._tc.get_or_add_tcPr(); m = "1C1917" if r == 0 else "DDD8D3"
            pr.insert(0, parse_xml(f'<a:lnB {A} w="{15875 if r == 0 else 9525}"><a:solidFill><a:srgbClr val="{m}"/></a:solidFill></a:lnB>'))
    return t
def cat(s, file, box, x, y, w=None, h=None, mo_ta=""):
    im = Image.open(os.path.join(ANH, file)).convert("RGB")
    if box: im = im.crop(box)
    b = io.BytesIO(); im.save(b, "JPEG", quality=92); b.seek(0)
    pic = s.shapes.add_picture(b, Cm(x), Cm(y), Cm(w) if w else None, Cm(h) if h else None); pic._element.nvPicPr.cNvPr.set("descr", mo_ta); return pic
so = [0]
def slide(tieu_de, chuong="", ghi="", toi=False, rong=30.6, cao=1.6, co=28, phu=None):
    s = prs.slides.add_slide(LAY); so[0] += 1
    s.background.fill.solid(); s.background.fill.fore_color.rgb = TOI if toi else NEN
    t = s.shapes.title; t.left, t.top, t.width, t.height = Cm(1.6), Cm(.9), Cm(rong), Cm(cao); tf = t.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    tf.margin_left = Cm(.1); tf.margin_top = 0; p = tf.paragraphs[0]; p.alignment = T; viet(p, tieu_de, co, True, SANG if toi else CHU)
    if phu: chu(s, 1.6, 2.45, 30.6, .9, phu, 15, mau=MOT if toi else MO)
    if chuong:
        chu(s, 1.6, 17.95, 22, .7, chuong, 11, mau=MOT if toi else MO)
        b = chu(s, 29.7, 17.95, 2.6, .7, "", 11, canh=P_); pp = b.text_frame.paragraphs[0]._p
        for r in pp.findall('{http://schemas.openxmlformats.org/drawingml/2006/main}r'): pp.remove(r)
        pp.append(parse_xml(f'<a:fld {A} id="{{B6F15528-21DE-4FAA-801E-634DDDAF4B2B}}" type="slidenum"><a:rPr lang="vi-VN" sz="1100"><a:solidFill><a:srgbClr val="{"B8AFA6" if toi else "6B645E"}"/></a:solidFill><a:latin typeface="Segoe UI"/></a:rPr><a:t>{so[0]}</a:t></a:fld>'))
    if ghi: s.notes_slide.notes_text_frame.text = ghi
    return s
def muc(s, x, y, w, dau, ds, mau=CHU, size=17, gian=9):
    chu(s, x, y, w, .9, dau, 18, True, mau); ke(s, x+.1, y+1.05, x+w, y+1.05, mau, 1.5); return gach(s, x, y+1.35, w, 10, ds, size, gian)

# ==== 1. Bia
s = slide("Phần mềm quản lý nhà hàng", ghi="Chào thầy, nhóm 10 trình bày đồ án phần mềm quản lý nhà hàng. Giới thiệu từng thành viên.\nMột câu mở đầu: phần mềm đi trọn một lượt khách, từ lúc mở bàn tới lúc ra báo cáo doanh thu.", toi=True, rong=20, cao=2, co=40)
s.shapes.title.top = Cm(2.6)
chu(s, 1.6, 1.3, 22, .8, "HUTECH · Khoa Công nghệ thông tin · Công nghệ phần mềm (CMP101)", 13, mau=MOT)
chu(s, 1.6, 4.9, 18.5, 1.8, "Mở bàn, gọi món, bếp, thanh toán và báo cáo trên một ứng dụng web", 20, mau=MOT)
chu(s, 22.6, 2.75, 5.4, 4, ["Nhóm 10", "Lương Trí Thuần", "Trương Thế Tài", "Trần Vũ Luân"], 15, mau=SANG, gian=4); chu(s, 28, 2.75, 4.4, 4, [" ", "2410060364", "2410060393", "2410060399"], 15, mau=MOT, gian=4, canh=P_)
chu(s, 22.6, 6.35, 10, .8, "GVHD: ThS. Nguyễn Hữu Trung", 15, mau=CAM)
cat(s, "16_tong_quan.jpg", (345, 312, 2027, 812), 1.7, 8.6, w=30.5, mo_ta="Màn hình Tổng quan: doanh thu 7 ngày, hóa đơn, bàn và món đang bán")

# ==== 2. Noi dung
s = slide("Nội dung trình bày", "Nhóm 10", "Đi nhanh, không đọc từng dòng. Báo trước cho thầy: phần demo nằm ở chương 4.")
for i, (m, n) in enumerate([("Hiện trạng và yêu cầu", "Quy trình giấy, cách tính tiền, 11 yêu cầu, 3 sprint"), ("Mô hình hóa yêu cầu", "DFD, use case, tuần tự"), ("Thiết kế", "Kiến trúc, dữ liệu, xử lý thanh toán"), ("Cài đặt, thử nghiệm, phát hành", "Demo, pipeline, kiểm thử, bảo trì"), ("Tổng kết", "Kết quả, khuyết điểm, hướng mở rộng")]):
    y = 3.6 + i*2.75
    chu(s, 1.6, y, 2.4, 1.8, str(i+1), 36, True, CAMD, neo=MSO_ANCHOR.MIDDLE); chu(s, 4.4, y, 13, 1.8, m, 22, True, neo=MSO_ANCHOR.MIDDLE); chu(s, 18, y, 14.2, 1.8, n, 16, mau=MO, neo=MSO_ANCHOR.MIDDLE)
    if i < 4: ke(s, 1.7, y+2.25, 32.2, y+2.25)

# ==== 3. Hien trang
C1 = "Chương 1 · Hiện trạng và yêu cầu"
s = slide("Làm bằng giấy hay sai nhất khi chuyển phiếu và cộng tiền", C1, "Nói rõ đây là nhà hàng giả định, 12 bàn, 3 khu vực; nhóm chưa khảo sát nơi có thật.\nĐi theo sáu bước từ trái sang phải, dừng ở bước 3 và bước 5: phiếu thất lạc làm sai món, cộng tay làm sai tiền.", phu="Một lượt khách ở nhà hàng giả định, 12 bàn, 3 khu vực")
B = [("Phục vụ", "Tìm bàn trống, mời khách ngồi", "Khu vực xa phải đi tới mới biết"), ("Phục vụ", "Ghi món vào phiếu hai liên", "Chữ khó đọc, ghi món đã hết"), ("Phục vụ", "Mang phiếu vào bếp và ra quầy", "Phiếu thất lạc, hai liên không khớp khi gọi thêm"), ("Bếp", "Nấu theo thứ tự phiếu", "Phiếu lẫn nhau, món gọi trước ra sau"), ("Thu ngân", "Tra giá, cộng tiền, viết hóa đơn", "Sai giá, sót món, nhầm giảm giá và VAT"), ("Quản lý", "Cộng sổ doanh thu cuối ngày", "Chỉ có số liệu sau giờ đóng cửa")]
b = 30.5/6; ke(s, 2.5, 5.2, 1.7+5*b+.8, 5.2, KE, 2)
for i, (a, v, l) in enumerate(B):
    x = 1.7+i*b; n = i in (2, 4)
    hinh(s, EL, x+.8, 5.2, 1.6, 1.6, str(i+1), 18, True, CAM if n else NEN, CAM if n else CHU)
    chu(s, x-.1, 6.5, b-.4, .8, a, 14, mau=MO); chu(s, x-.1, 7.25, b-.4, 3, v, 17, True)
    chu(s, x-.1, 12.2, b-.4, 4, l, 17, n, CAMD if n else CHU)
ke(s, 1.7, 10.9, 32.2, 10.9); chu(s, 1.6, 11.2, 12, .8, "Chỗ hay sai", 14, mau=MO)

# ==== 4. Tinh tien
s = slide("VAT tính trên số tiền sau khi đã giảm giá", C1, "Tính lại ví dụ ngay trên slide: 2 phở bò, 1 bò lúc lắc, giảm 10%.\nThầy có thể hỏi vì sao VAT tính sau giảm giá: khách chỉ chịu thuế trên số tiền thực trả.\nBáo cáo có đủ 12 quy định và 7 công thức; ở đây chọn những quy định ảnh hưởng tới tiền và hóa đơn.")
chu(s, 1.6, 3.4, 14, .9, "Hóa đơn ví dụ, giảm 10%", 18, True)
bang(s, 1.6, 4.4, [9.6, 4.4], [["Khoản", "Số tiền"], ["2 × Phở bò (55.000 đ)", "110.000 đ"], ["1 × Bò lúc lắc (120.000 đ)", "120.000 đ"], ["Tạm tính", "230.000 đ"], ["Giảm giá 10%", "− 23.000 đ"], ["VAT 8% của 207.000 đ", "+ 16.560 đ"], ["Tổng cộng", "223.560 đ"]], 18, 1.6, nhan=(6,), phai=(1,))
chu(s, 18, 3.4, 14, .9, "Quy định giữ cho hóa đơn không sai", 18, True)
bang(s, 18, 4.4, [2.2, 12], [["Mã", "Quy định"], ["QĐ2", "Mỗi bàn tối đa một hóa đơn đang phục vụ"], ["QĐ4", "Giá món chốt lúc gọi, mỗi lần 1–50 phần"], ["QĐ5", "Chỉ xóa món khi bếp chưa làm"], ["QĐ7", "Giảm giá từ 0% đến 50%"], ["QĐ8", "Bếp xong hết mới thanh toán"], ["QĐ12", "VNPay: đúng chữ ký, đúng tiền, ghi một lần"]], 16, 1.6, dam_cot=(0,))

# ==== 5. Yeu cau chuc nang
s = slide("Sáu yêu cầu bắt buộc đủ cho một lượt phục vụ trọn vẹn", C1, "Sáu yêu cầu bắt buộc nối nhau thành một lượt khách. Năm yêu cầu còn lại giúp quản trị và thêm tiện ích. Cả 11 đều đã làm xong.")
for x, w, d, ds in ((1.6, 18, "Bắt buộc", [("REQ-01", "Đăng nhập, phân quyền", "Bốn vai trò"), ("REQ-02", "Sơ đồ bàn, mở bàn", "Phục vụ"), ("REQ-03", "Gọi món", "Phục vụ"), ("REQ-04", "Màn hình bếp", "Bếp"), ("REQ-05", "Thanh toán", "Thu ngân"), ("REQ-06", "Báo cáo doanh thu", "Quản lý")]), (21.4, 10.8, "Nên có, có thể có", [("REQ-07", "Khu vực, bàn"), ("REQ-08", "Thực đơn"), ("REQ-09", "Nhân viên"), ("REQ-10", "Thanh toán VNPay"), ("REQ-11", "Chatbot (có thể có)")])):
    chu(s, x, 3.4, w, .9, d, 18, True, CAMD if x < 5 else CHU); to = x < 5
    bang(s, x, 4.4, [2.8, 9.8, 5.4] if to else [2.8, 8], [["Mã", "Yêu cầu", "Ai dùng"] if to else ["Mã", "Yêu cầu"]] + [list(r) for r in ds], 19 if to else 16, 1.9, dam_cot=(1,) if to else ())

# ==== 6. Phi chuc nang
s = slide("Cả sáu yêu cầu phi chức năng đều đo được và đều đạt", C1, "Số đo tốc độ lấy trên máy phát triển với H2, chưa đại diện cho máy chủ thật.\np95 27 ms nghĩa là 95% lượt gọi trả lời trong 27 mili giây.\nĐột biến giải thích kỹ ở phần kiểm thử.")
bang(s, 1.6, 3.4, [10.8, 11.2, 8.6], [["Yêu cầu", "Mức đề ra", "Đo được"], ["Tốc độ với 10 người dùng cùng lúc", "95% lượt gọi dưới 500 ms", "27 ms, 0 lỗi trong 800 lượt"], ["Khóa tài khoản là mất phiên", "Ngay lần gọi kế tiếp", "Đạt, trả 401"], ["Tính tiền chính xác", "Sai lệch 0 đồng, VNPay ghi một lần", "Đạt"], ["Món mới hiện ở bếp", "Trong 5 giây", "Đạt"], ["Dựng lại hệ thống", "Một lệnh, tối đa 5 phút", "1 phút 24 giây"], ["Test phát hiện lỗi ở phần tiền", "Ít nhất 90% đột biến", "100%"]], 18, 2, dam_cot=(2,))

# ==== 7. Scrum
s = slide("Nhóm chọn Scrum vì yêu cầu thay đổi giữa chừng", C1, "Vì sao không thác nước: chatbot và VNPay thêm ở sprint 2, giao diện làm lại hai lần.\nNói thật về phân bổ công việc: phần lớn mã do Thuần làm, có dùng AI. Tài và Luân tự nói phần của mình.")
tu = 1.7; k = 30.5/43                                                 # 19/11 - 31/12 = 43 ngay
for a, n, ten, nd, kq, m in ((0, 21, "Sprint 1 · 19/11 – 09/12", "Đăng nhập, bàn, gọi món, bếp, thanh toán, báo cáo", "12 việc, 55 điểm", XN), (21, 8, "Sprint 2 · 10–17/12", "Danh mục, chatbot, VNPay, MySQL", "12 việc, 47 điểm", CAMN), (29, 14, "Sprint 3 · 18/12 – 31/12", "Kiểm thử, Docker, CI/CD, báo cáo, demo", "Đang thực hiện", XN)):
    x = tu+a*k; w = n*k-.2; o = hinh(s, CN, x+w/2, 5.9, w, 4.6, "", nen=m, vien=None)
    chu(s, x+.3, 3.9, w-.5, 1, ten, 14, True); chu(s, x+.3, 4.95 if n > 8 else 4.95, w-.5, 2, nd, 14); chu(s, x+.3, 7.2, w-.5, .8, kq, 14, True, CAMD)
bang(s, 1.6, 9.4, [6.2, 7, 17.4], [["Thành viên", "Vai trò", "Việc được phân công"], ["Lương Trí Thuần", "Trưởng nhóm (PM)", "Backlog, backend, frontend, chatbot, VNPay, kiểm thử, Docker, CI/CD, báo cáo; có dùng AI"], ["Trương Thế Tài", "Lập trình viên (DEV)", "Giao diện nền tối, biểu đồ doanh thu, trang Tổng quan"], ["Trần Vũ Luân", "Phân tích nghiệp vụ (BA)", "Khảo sát yêu cầu, làm tài liệu"]], 16, 1.95, dam_cot=(0,))

# ==== 8. DFD 0
C2 = "Chương 2 · Mô hình hóa yêu cầu"
def tt(s, cx, cy, t, w=4.8, h=1.5, size=16): return hinh(s, CN, cx, cy, w, h, t, size, True, CAMN, CAM)
s = slide("DFD mức 0: bốn vai trò và VNPay trao đổi với hệ thống", C2, "Đi từng tác nhân: gửi gì vào, nhận gì ra. Bắt đầu từ Phục vụ rồi theo chiều kim đồng hồ.")
cx, cy, ew, eh = 16.9, 10.3, 8.4, 5
for x, y, t, vao, ra in ((4.1, 5.2, "Phục vụ", "mã bàn, món, ghi chú", "sơ đồ bàn, hóa đơn"), (4.1, 15.4, "Bếp", "trạng thái món mới", "món cần làm"), (29.7, 4.6, "Thu ngân", "giảm giá, hình thức", "bảng tính, hóa đơn"), (29.7, 10.3, "Quản lý", "danh mục, khoảng ngày", "báo cáo, danh sách"), (29.7, 16, "VNPay", "kết quả giao dịch", "yêu cầu thanh toán")):
    x0 = x+(2.4 if x < cx else -2.4); g = math.atan2((y-cy)/(eh/2), (x0-cx)/(ew/2)); hg = 1 if x > cx else -1
    for d, l, vao_ in ((-.4, vao, True), (.4, ra, False)):
        a = (x0, y+d); e = g+hg*d*.42; c = (cx+ew/2*math.cos(e), cy+eh/2*math.sin(e)); ke(s, *(a+c if vao_ else c+a), CHU, 1.25, ten=True)
        w = len(l)*.245+.3; chu(s, (a[0]+c[0])/2-w/2, (a[1]+c[1])/2+d*1.15-.33, w, .66, l, 13, canh=G, neo=MSO_ANCHOR.MIDDLE, nen=NEN)
    tt(s, x, y, t)
hinh(s, EL, cx, cy, ew, eh, "0\nHệ thống quản lý\nnhà hàng", 18, True, NEN, CHU, day=2)

# ==== 9. DFD 1
s = slide("DFD mức 1: kho HoaDon là nơi các tiến trình gặp nhau", C2, "Theo một lượt khách: tiến trình 2 mở bàn, 3 gọi món, 4 bếp, 5 thanh toán, 6 báo cáo. Cả năm đều chạm kho HoaDon.\nTiến trình 7 gộp quản lý khu vực, thực đơn, nhân viên. Kho Ban vẽ hai lần để tránh đường cắt. PhienDangNhap nằm trong bộ nhớ, không phải bảng. Chatbot chỉ đọc nên không vẽ.")
fx = lambda x: 1.7+x*30.5/1700
fy = lambda y: 2.75+y*14.6/1120
PR = {"1": ("Đăng nhập", 490, 1000), "2": ("Sơ đồ, mở bàn", 490, 120), "3": ("Gọi món", 490, 370), "4": ("Xử lý tại bếp", 490, 610), "5": ("Thanh toán", 1210, 130), "6": ("Báo cáo", 1210, 590), "7": ("Danh mục", 1210, 860), "8": ("Trả qua VNPay", 1210, 360)}
KS = {"Ban": 80, "HoaDon": 225, "ChiTietHoaDon": 370, "GiaoDichVnPay": 500, "MonAn": 640, "KhuVuc": 760, "Ban ": 855, "NhanVien": 950, "PhienDangNhap": 1060}
EN = {"Phục vụ": (110, 245), "Bếp": (110, 610), "Nhân viên": (110, 1000), "Thu ngân": (1590, 130), "VNPay": (1590, 360), "Quản lý": (1590, 725)}
pw, ph_, kw = 4.3, 1.75, 4.9
for ma, kho, c in [("2","Ban","rw"),("2","HoaDon","rw"),("3","HoaDon","r"),("3","ChiTietHoaDon","w"),("3","MonAn","r"),("4","ChiTietHoaDon","rw"),("4","HoaDon","r"),("5","Ban","w"),("5","HoaDon","rw"),("5","ChiTietHoaDon","r"),("8","GiaoDichVnPay","rw"),("6","HoaDon","r"),("6","ChiTietHoaDon","r"),("7","MonAn","rw"),("7","KhuVuc","rw"),("7","Ban ","rw"),("7","NhanVien","rw"),("1","NhanVien","r"),("1","PhienDangNhap","w")]:
    x, y = fx(PR[ma][1]), fy(PR[ma][2]); q = (fx(850)+(-kw/2 if x < 16 else kw/2), fy(KS[kho])); p = bien_el(x, y, pw, ph_, *q); n = kho == "HoaDon"
    ke(s, *p, *q, CAMD if n else MO, 1.75 if n else 1, ten="w" in c, hai="r" in c)
for e, ms in (("Phục vụ", "23"), ("Bếp", "4"), ("Nhân viên", "1"), ("Thu ngân", "5"), ("VNPay", "8"), ("Quản lý", "67")):
    x, y = fx(EN[e][0]), fy(EN[e][1]); x0 = x+(1.65 if x < 16 else -1.65)
    for m in ms: ke(s, x0, y, *bien_el(fx(PR[m][1]), fy(PR[m][2]), pw, ph_, x0, y), MO, 1, True, True)
    tt(s, x, y, e, 3.3, 1.1, 14)
x = fx(1210); ke(s, x, fy(360)-ph_/2, x, fy(130)+ph_/2, MO, 1, True); chu(s, x+.1, fy(245)-.3, 2.4, .6, "ghi nhận", 12, mau=MO)
for m, (t, x, y) in PR.items(): hinh(s, EL, fx(x), fy(y), pw, ph_, m+"\n"+t, 13, True, NEN, CHU)
for t, y in KS.items():
    n = t == "HoaDon"; X, Y = fx(850), fy(y); hinh(s, CN, X, Y, kw, .92, t.strip(), 13, True, CAM if n else XN, None)
    for d in (-.46, .46): ke(s, X-kw/2, Y+d, X+kw/2, Y+d, CHU, 1.25)

# ==== 10. Use case
s = slide("Mỗi vai trò chỉ thấy và gọi được chức năng của mình", C2, "Quản lý cũng làm được việc của ba vai trò còn lại; hình chỉ nối phần riêng để giảm đường nối.\nPhân quyền kiểm tra ở máy chủ: gọi sai vai trò bị trả 403, không chỉ ẩn menu.")
hinh(s, CN, 16.9, 10.1, 18.6, 14.6, "", nen=NEN, vien=CHU); chu(s, 7.8, 2.85, 9, .7, "Hệ thống quản lý nhà hàng", 13, True)
U = {"sd": ("Xem sơ đồ bàn", 12.3, 4.5), "mb": ("Mở bàn", 12.3, 6.2), "gm": ("Gọi món, ghi chú", 12.3, 7.9), "xm": ("Xóa món, hủy bàn", 12.3, 9.6), "bep": ("Cập nhật món ở bếp", 12.3, 11.4), "dn": ("Đăng nhập, đăng xuất", 12.3, 14), "cb": ("Hỏi chatbot", 12.3, 15.9),
     "tt": ("Thanh toán hóa đơn", 21.5, 6.9), "vnp": ("Trả qua VNPay", 21.5, 9), "in": ("In hóa đơn", 21.5, 10.55), "bc": ("Xem báo cáo doanh thu", 21.5, 12), "qb": ("Quản lý khu vực, bàn", 21.5, 13.45), "td": ("Quản lý thực đơn", 21.5, 14.9), "nv": ("Quản lý nhân viên", 21.5, 16.35)}
uw, uh = 7, 1.2
AC = {"pv": ("Phục vụ", 4.6, 6.6), "be": ("Bếp", 4.6, 10.8), "nn": ("Nhân viên", 4.6, 14.8), "tn": ("Thu ngân", 29.3, 6.2), "ql": ("Quản lý", 29.3, 12.6)}
for a, ds in {"pv": ["sd", "mb", "gm", "xm"], "be": ["bep"], "nn": ["dn", "cb"], "tn": ["sd", "tt", "vnp", "in"], "ql": ["tt", "bc", "qb", "td", "nv"]}.items():
    ax, ay = AC[a][1]+(.75 if AC[a][1] < 16 else -.75), AC[a][2]
    for u in ds: _, x, y = U[u]; ke(s, ax, ay, *( (x+uw/2, y) if ax > x else (x-uw/2, y) ), MO, 1)
for t, x, y in U.values(): hinh(s, EL, x, y, uw, uh, t, 14, False, CAMN if t in ("Thanh toán hóa đơn",) else NEN, CAM if t == "Thanh toán hóa đơn" else CHU)
ke(s, 21.5, 9-uh/2, 21.5, 6.9+uh/2, CAMD, 1.25, True, dut=True, dau="arrow"); chu(s, 21.6, 7.65, 3, .6, "«extend»", 12, mau=CAMD)
for t, x, y in AC.values():
    hinh(s, EL, x, y-.85, .7, .7, "", nen=NEN); ke(s, x, y-.5, x, y+.35, CHU, 1.5); ke(s, x-.55, y-.15, x+.55, y-.15, CHU, 1.5); ke(s, x, y+.35, x-.45, y+.95, CHU, 1.5); ke(s, x, y+.35, x+.45, y+.95, CHU, 1.5)
    chu(s, x-2, y+1, 4, .75, t, 15, True, canh=G)
def tq(ds):                                                           # tong quat hoa: tam giac rong o dau cuoi
    for p, q in zip(ds, ds[1:]): ke(s, *p, *q, MO, 1)
tq([(4.6, 12.55), (4.6, 13)]); tq([(3.7, 6.6), (2.3, 6.6), (2.3, 14.8), (3.45, 14.8)]); tq([(30.3, 6.2), (31.8, 6.2), (31.8, 17.7), (4.6, 17.7), (4.6, 16.95)]); tq([(30.3, 12.6), (31.8, 12.6)])
for x, y, r in ((4.6, 13.2, 180), (3.6, 14.8, 90), (4.6, 16.75, 0)): o = hinh(s, MSO_SHAPE.ISOSCELES_TRIANGLE, x, y, .45, .4, "", nen=NEN, vien=MO, day=1); o.rotation = r

# ==== 11. Tuan tu
s = slide("Một lượt phục vụ đi qua 12 bước, ba vai trò", C2, "Đây cũng là kịch bản demo ở chương 4. Bước 7: màn hình bếp hỏi lại mỗi 5 giây.\nBước 12 chỉ chạy khi bếp đã xong hết món; lúc đó hóa đơn đóng và bàn về trống.")
X = {"Phục vụ": 3.3, "Giao diện": 9.7, "Máy chủ": 17, "CSDL": 23.2, "Bếp": 26.9, "Thu ngân": 30.6}
for t, x in X.items(): ke(s, x, 4.1, x, 17.5, KE, 1.25, dut=True); hinh(s, CN, x, 3.5, 3.3, 1.15, t, 15, True, CAMN if t in ("Phục vụ", "Bếp", "Thu ngân") else XN, CAM if t in ("Phục vụ", "Bếp", "Thu ngân") else CHU)
for i, (a, b_, t) in enumerate([("Phục vụ", "Giao diện", "1. Bấm Mở bàn"), ("Giao diện", "Máy chủ", "2. POST /ban/{mã}/mo-ban"), ("Máy chủ", "CSDL", "3. Tạo hóa đơn"), ("Phục vụ", "Giao diện", "4. Chọn món, bấm Gọi món"), ("Giao diện", "Máy chủ", "5. POST /hoa-don/{mã}/mon"), ("Máy chủ", "CSDL", "6. Lưu món, Chờ làm"), ("Bếp", "Máy chủ", "7. GET /bep/mon-cho, 5 giây một lần"), ("Bếp", "Máy chủ", "8. PUT Đang làm, rồi Đã xong"), ("Thu ngân", "Máy chủ", "9. GET /tam-tinh, kèm mức giảm giá"), ("Máy chủ", "Thu ngân", "10. Tạm tính, VAT 8%, tổng cộng"), ("Thu ngân", "Máy chủ", "11. POST /thanh-toan, kèm hình thức"), ("Máy chủ", "CSDL", "12. Đóng hóa đơn, trả bàn")]):
    y = 5.25+i*1.09; p, q = X[a], X[b_]; tr = i == 9; ke(s, p, y, q, y, CAMD if tr or i == 11 else CHU, 1.5, True, dut=tr)
    w = len(t)*.247+.3; m = (17.25 if min(p, q) == 17 else min(p, q)+.25); chu(s, m, y-.72, w, .62, t, 13, i == 11, CAMD if i == 11 else CHU, nen=NEN, neo=MSO_ANCHOR.MIDDLE)

# ==== 12. C4
C3 = "Chương 3 · Thiết kế"
s = slide("Một máy chủ duy nhất, chia ba tầng", C3, "C4 mức container. Trình duyệt gọi API kèm mã phiên; máy chủ kiểm tra quyền rồi mới xử lý nghiệp vụ.\nVNPay báo kết quả bằng hai đường: trình duyệt quay về và IPN gọi thẳng máy chủ.")
hinh(s, CN, 17.2, 10.4, 14.4, 14, "", nen=NEN, vien=MO); chu(s, 10.2, 3.55, 9, .7, "Hệ thống quản lý nhà hàng", 13, mau=MO)
def khoi(cx, cy, w, h, dau, dong, nen, vien):
    hinh(s, CN, cx, cy, w, h, "", nen=nen, vien=vien, day=1.5); chu(s, cx-w/2+.2, cy-h/2+.25, w-.4, .95, dau, 18, True, canh=G); chu(s, cx-w/2+.2, cy-h/2+1.2, w-.4, h-1.3, dong, 14, mau=CHU, canh=G)
khoi(17.2, 5.9, 12, 2.9, "Ứng dụng web", ["React 18, Vite 4.5", "Hiện màn hình theo vai trò"], CAMN, CAM); khoi(17.2, 10.6, 12, 2.9, "Máy chủ API", ["Java 21, Spring Boot 4.1", "Phân quyền, quy tắc nghiệp vụ, chatbot"], CAMN, CAM); khoi(17.2, 15.3, 12, 2.9, "Cơ sở dữ liệu", ["MySQL 8; H2 khi chạy thử và kiểm thử", "7 bảng"], XN, CHU)
khoi(4.4, 5.9, 5.4, 2.9, "Người dùng", ["Phục vụ, Bếp,", "Thu ngân, Quản lý"], NEN, CHU); khoi(29.4, 10.6, 5.6, 2.9, "VNPay", ["Cổng thanh toán", "môi trường thử"], NEN, CHU)
ke(s, 7.1, 5.9, 11.2, 5.9, CHU, 1.5, True); chu(s, 7.6, 5.1, 2.3, .7, "HTTP", 13, canh=G)
ke(s, 17.2, 7.35, 17.2, 9.15, CHU, 1.5, True, True); chu(s, 17.5, 7.9, 6.6, .7, "JSON qua /api, kèm mã phiên", 13)
ke(s, 17.2, 12.05, 17.2, 13.85, CHU, 1.5, True, True); chu(s, 17.5, 12.6, 5, .7, "JPA, JDBC", 13)
ke(s, 23.2, 5.9, 29.4, 5.9, CHU, 1.5); ke(s, 29.4, 5.9, 29.4, 9.15, CHU, 1.5, True); chu(s, 25, 5.1, 7.4, .7, "chuyển hướng có chữ ký", 13)
ke(s, 26.6, 10.6, 23.2, 10.6, CHU, 1.5, True); chu(s, 24.6, 9.8, 1.9, .7, "IPN", 13, canh=G)

# ==== 13. Quyet dinh
s = slide("Năm quyết định thiết kế và lý do chọn", C3, "Chọn một hai quyết định để nói kỹ, ví dụ phiên trong RAM: khóa tài khoản là mất quyền ngay, đổi lại khởi động lại máy chủ thì phải đăng nhập lại.")
bang(s, 1.6, 3.4, [7.6, 6.6, 16.4], [["Nhóm chọn", "Thay vì", "Lý do"], ["Một máy chủ", "Microservice", "Gọi món và thanh toán nằm chung một giao dịch dữ liệu"], ["Hỏi lại mỗi 5 giây", "WebSocket", "Đủ kịp thời cho bếp, ít mã hơn"], ["Phiên trong RAM", "JWT", "Khóa tài khoản là mất quyền ngay"], ["Chép giá lúc gọi món", "Tra giá hiện tại", "Đổi giá không làm sai hóa đơn cũ"], ["Chatbot theo luật", "AI trả phí", "Không tốn phí, không gửi dữ liệu ra ngoài"]], 18, 2.4, dam_cot=(0,))

# ==== 14. ERD
s = slide("Bảy bảng, hóa đơn ở trung tâm", C3, "ChiTietHoaDon giữ tên và giá lúc gọi, nên đổi giá món không ảnh hưởng hóa đơn cũ.\nNhanVien không nối khóa ngoại: hóa đơn chép họ tên người mở bàn và thu ngân. GiaoDichVnPay giữ mã hóa đơn để đối soát.")
def erd(x, y, w, ten, cot, chinh=False):
    h = .95+.68*len(cot)+.15; hinh(s, CN, x+w/2, y+h/2, w, h, "", nen=NEN, vien=CAM if chinh else CHU, day=1.75 if chinh else 1.25); hinh(s, CN, x+w/2, y+.475, w, .95, ten, 15, True, CAM if chinh else XN, CAM if chinh else CHU)
    chu(s, x+.2, y+1.02, w-.4, .68*len(cot), cot, 14); return y+h
y1 = erd(1.7, 3.3, 7.6, "KhuVuc", ["PK  maKV", "tenKV (không trùng)"]); y2 = erd(1.7, 7.7, 7.6, "Ban", ["PK  maBan", "FK  maKV", "tenBan, soGhe", "trangThai"]); erd(1.7, 13.1, 7.6, "NhanVien", ["PK  maNV", "tenDangNhap, matKhauHash", "hoTen, vaiTro, hoatDong"])
y3 = erd(12.6, 3.3, 9, "HoaDon", ["PK  maHD", "FK  maBan", "nhanVienMo, thuNgan", "gioVao, gioRa, trangThai", "tamTinh, tienGiam", "tienVat, tongTien", "hinhThucThanhToan"], True); y4 = erd(12.6, 11.2, 9, "ChiTietHoaDon", ["PK  id", "FK  maHD", "FK  maMon", "tenMon, donGia chốt lúc gọi", "soLuong, ghiChu", "trangThaiBep"])
erd(25, 3.3, 7.2, "GiaoDichVnPay", ["PK  maGiaoDich", "maHD (tham chiếu)", "soTien, trangThai", "maPhanHoi, nganHang"]); erd(25, 11.2, 7.2, "MonAn", ["PK  maMon", "tenMon, donGia", "conBan"])
def noi(p, q, a, b_, dut=False):
    ke(s, *p, *q, CAMD if dut else CHU, 1.5, dut=dut); d = p[0] == q[0]
    chu(s, p[0]+.1, p[1]+(.05 if d else -.7), .8, .65, a, 14, True, CAMD); chu(s, q[0]+(.1 if d else -.9), q[1]-.7, .8, .65, b_, 14, True, CAMD, T if d else P_)
noi((5.5, y1), (5.5, 7.7), "1", "n"); noi((17.1, y3), (17.1, 11.2), "1", "n"); noi((9.3, 8.2), (12.6, 8.2), "1", "n"); noi((21.6, 13), (25, 13), "n", "1"); noi((21.6, 5.4), (25, 5.4), "1", "n", True)
chu(s, 25, 15.4, 7.3, 1.8, ["Nét liền: khóa ngoại", "Nét đứt: tham chiếu theo mã"], 13, mau=MO)

# ==== 15. XL-05
s = slide("Thanh toán: kiểm tra đủ điều kiện rồi mới tính tiền", C3, "Toàn bộ nằm trong một giao dịch dữ liệu: lỗi giữa chừng thì hóa đơn và bàn đều giữ nguyên.\nVNPay dùng lại đúng xử lý này nên hai cách trả tiền không lệch nhau.")
tt(s, 4.1, 5.5, "Thu ngân", 4.8, 1.5)
for i, (x, t) in enumerate(((12.6, "5.1\nKiểm tra điều kiện"), (20.4, "5.2\nTính tiền"), (28.6, "5.3\nGhi nhận, trả bàn"))): hinh(s, EL, x, 5.5, 5.4, 2.3, t, 15, True, NEN, CHU, day=1.5)
for a, b_, l, w in ((6.5, 9.9, ["giảm giá,", "hình thức"], 3), (15.3, 17.7, "tạm tính", 2.2), (23.1, 25.9, "bảng tính", 2.4)): ke(s, a, 5.5, b_, 5.5, CHU, 1.5, True); chu(s, (a+b_)/2-w/2-.1, 4.0 if isinstance(l, list) else 4.65, w, 1.3, l, 13, canh=G)
for x, t, w in ((12.6, "HoaDon, ChiTietHoaDon", False), (28.6, "HoaDon, Ban", True)):
    hinh(s, CN, x, 8.7, 6, .95, t, 14, True, XN, None); [ke(s, x-3, 8.7+d, x+3, 8.7+d, CHU, 1.25) for d in (-.475, .475)]; ke(s, x, 6.65, x, 8.2, CHU, 1.25, ten=w, hai=not w)
muc(s, 1.6, 10.7, 14.4, "Từ chối khi", ["Hóa đơn đã đóng, hoặc chưa có món", "Còn món bếp chưa làm xong", "Giảm giá ngoài 0–50%", "Hình thức thanh toán không hợp lệ"], rgb("B91C1C"), 17, 7); muc(s, 17.8, 10.7, 14.4, "Khi hợp lệ", ["Tính tiền, làm tròn đến đồng", "Ghi số tiền, thu ngân và giờ ra", "Trả bàn về trống", "VNPay dùng lại đúng xử lý này"], LUC, 17, 7)

# ==== 16-21. Demo: nen toi, moi man hinh mot slide
C4 = "Chương 4 · Cài đặt, thử nghiệm, phát hành"
def demo(td, ds, file, box, x, y, w=None, h=None, ghi="", mo_ta="", y0=4.8):
    s = slide(td, C4, ghi, True, rong=x-3 if h or x > 5 else 30.6, cao=4.2 if x > 5 else 1.6)
    cat(s, file, box, x, y, w, h, mo_ta or td)
    if x > 5: gach(s, 1.6, y0, x-3.2, 9, ds, 19, 14, SANG)
    else: chu(s, 1.6, 2.5, 30.6, .9, ds, 16, mau=MOT)
    return s
demo("Nhìn một lần là biết bàn nào có khách", ["12 bàn chia theo ba khu vực", "Bàn có khách tô cam, kèm tạm tính", "Số món bếp chưa làm hiện ngay trên bàn"], "02_so_do_ban.jpg", (345, 110, 1425, 1060), 12.2, 0, h=19.05, ghi="Demo 1. Đăng nhập phucvu, chỉ ra menu ít hơn quản lý. Mở một bàn trống, bàn đổi sang màu cam.", y0=6)
demo("Gọi món ngay tại bàn, bếp nhận trong 5 giây", ["Chọn món, số lượng, ghi chú “Ít cay”", "Bàn 1 đang tạm tính 190.000 đ", "Nút Xóa chỉ còn khi bếp chưa làm"], "03_goi_mon.jpg", (1424, 226, 2012, 1016), 18.6, 1.1, h=16.4, ghi="Demo 2. Gọi 2 phở bò, ghi chú ít cay, và 1 bò lúc lắc. Xóa thử một món rồi gọi lại.")
demo("Bếp làm theo thứ tự gọi, ghi chú không bị sót", "Món đi một chiều: Chờ làm, Đang làm, Đã xong. Màn hình tự làm mới mỗi 5 giây.", "04_bep.jpg", (345, 300, 2035, 1000), 1.7, 4.3, w=30.5, ghi="Demo 3. Đăng nhập bep ở cửa sổ khác. Món vừa gọi tự hiện. Bấm Bắt đầu làm cho một món, chưa bấm Xong vội.")
demo("Bếp chưa xong thì chưa thu tiền được", ["Bàn 5: 230.000 đ, thêm VAT 18.400 đ", "Đổi mức giảm giá, tổng tiền tính lại ngay", "Thu xong: in hóa đơn, bàn về trống"], "06_thanh_toan.jpg", (606, 94, 1446, 1058), 17, 1.1, h=16.4, ghi="Demo 4. Đăng nhập thungan, thử thanh toán khi bếp chưa xong để thấy câu từ chối. Cho bếp bấm Xong, thanh toán tiền mặt, xem hóa đơn.")
demo("VNPay chỉ được ghi nhận khi đúng chữ ký và đúng tiền", ["Hóa đơn #4, 270.000 đ, trả bằng thẻ thử", "Kiểm chữ ký, số tiền, mã phản hồi", "Kết quả gửi lặp vẫn chỉ ghi một lần"], "14_vnpay_sandbox.png", (315, 80, 867, 408), 14, 4.1, w=18.2, ghi="Demo 5. Chọn hình thức VNPay, trả bằng thẻ thử, quay về màn hình kết quả. Nhớ tắt VPN trước khi demo vì trang VNPay có thể không mở được.\nĐây là môi trường thử, chưa phải tiền thật.", y0=6)
demo("Quản lý xem doanh thu ngay, không chờ cộng sổ", "Doanh thu đã trừ giảm giá, đã gồm VAT; chỉ tính hóa đơn đã thanh toán.", "05_bao_cao.jpg", (345, 225, 2035, 765), 1.7, 5.4, w=30.5, ghi="Demo 6. Đăng nhập quanly, mở Báo cáo, chọn 7 ngày. Ảnh chụp ngày 23/12 có 1 hóa đơn 277.020 đ.\nNếu thầy hỏi vì sao tổng tiền món bán chạy khác doanh thu: món bán chạy tính theo giá món, chưa trừ giảm giá và chưa gồm VAT.")
demo("Chatbot trả lời bằng dữ liệu thật và tôn trọng phân quyền", ["Hỏi giá món, bàn trống, doanh thu", "Chỉ Quản lý hỏi được doanh thu", "Chạy theo luật, không gọi dịch vụ ngoài"], "10_chatbot.jpg", (1444, 276, 2012, 1120), 19.6, 1.1, h=16.4, ghi="Demo 7. Hỏi “doanh thu hôm nay” bằng quanly, rồi hỏi lại bằng phucvu để thấy bị từ chối.")

# ==== Pipeline
s = slide("Mỗi pull request được tự kiểm tra trong khoảng 2 phút rưỡi", C4, "Số đo lấy ở PR #37: 2 phút 26 giây. Backend và frontend chạy song song, Docker chạy sau. Việc phát hành chỉ chạy khi có thẻ phiên bản.\nNói thật: các PR được gộp mà chưa có lượt duyệt của thành viên khác.")
Q = ["Issue Jira", "Nhánh feature", "Pull request", "Kiểm tra tự động", "Gộp develop", "Phát hành main"]; b = 30.5/6
for i, t in enumerate(Q):
    x = 1.7+i*b+(b-.9)/2; n = i == 3; hinh(s, CN, x, 4.7, b-.9, 1.7, t, 15, True, CAM if n else XN, None)
    if i: ke(s, x-(b-.9)/2-.8, 4.7, x-(b-.9)/2-.1, 4.7, CHU, 1.5, True)
for i, (a, t, d) in enumerate((("40 giây", "Backend", "Test đơn vị, test API, thử đột biến"), ("32 giây", "Frontend", "ESLint, dựng bản phát hành"), ("1 phút 24 giây", "Docker", "Dựng cả hệ thống, gọi thử 5 bước"))):
    x = 1.6+i*10.4; chu(s, x, 7.3, 9.6, 1.7, a, 32, True, CAMD); chu(s, x, 9.1, 9.6, .9, t, 18, True); chu(s, x, 10, 9.4, 1.6, d, 16, mau=MO)
ke(s, 1.7, 12.3, 32.2, 12.3)
chu(s, 1.6, 12.8, 14, .9, "Chạy trên máy khác", 18, True); o = hinh(s, CN, 9.1, 15.2, 14.8, 2.4, "", nen=TOI, vien=None); b_ = chu(s, 2.1, 14.35, 14, 1.8, ["docker compose up -d --build", "rồi mở localhost:5173"], 16, mau=SANG); b_.text_frame.paragraphs[0].runs[0].font.name = "Consolas"
chu(s, 18, 12.8, 14, .9, "Hạn chế", 18, True); chu(s, 18, 13.9, 14.2, 2.4, "Các pull request được gộp mà chưa có lượt duyệt của thành viên khác.", 17)

# ==== Kiem thu
s = slide("78 test tự động và 31 test case đều đạt", C4, "78 = 72 ca đơn vị và tích hợp + 6 ca API. 31 test case chạy bằng script gọi API của máy chủ thật, ngày 24/12/2026.\nChưa có test giao diện tự động và chưa test tải trên MySQL. Lỗi hóa đơn tự biến mất phát hiện khi chạy thử giao diện, không phải nhờ test tự động.")
for y, a, t in ((3.3, "78 / 78", "test tự động"), (6.7, "31 / 31", "test case gọi API")): chu(s, 1.6, y, 9, 1.8, a, 38, True, CAMD); chu(s, 1.6, y+1.85, 9, .9, t, 17)
chu(s, 1.6, 10.9, 8.4, 5, [("Chưa có: ", "test giao diện tự động, test tải trên MySQL")], 16, mau=MO)
chu(s, 11.4, 3.3, 20, .9, "Phần mềm từ chối đúng lúc", 18, True)
bang(s, 11.4, 4.2, [9.4, 11.4], [["Thử", "Kết quả"], ["Mở bàn đang có khách", "Từ chối: “Bàn 1 đang có khách”"], ["Thanh toán khi bếp chưa xong", "Từ chối"], ["Giảm giá 60%", "Từ chối: “Giảm giá từ 0 đến 50%”"], ["Khóa tài khoản đang dùng", "Phiên cũ hết hiệu lực"]], 15, 1.05, dau_cao=.8)
chu(s, 11.4, 10.3, 20, .9, "Lỗi đã gặp", 18, True)
bang(s, 11.4, 11.2, [14.4, 6.4], [["Lỗi", "Tình trạng"], ["Ô ghi chú tràn khung, chữ trên nút viết hoa", "Đã sửa"], ["Nút Xóa trong bảng gọi món bị che", "Đã sửa"], ["Hóa đơn tự biến mất sau khi thu tiền", "Đã sửa, bản 1.0.1"], ["Nút chatbot che góc phải dưới khi màn hình thấp", "Còn mở"]], 15, 1.05, dau_cao=.8)

# ==== Dot bien
s = slide("Test cũ chạy qua 91% dòng mã nhưng bỏ lọt 12 trên 33 lỗi cấy vào", C4, "Đột biến là cố ý sửa sai mã rồi xem test có báo không. Bộ cũ: 39/43 dòng, bắt 21/33 đột biến. Bộ mới: 43/43 dòng, 33/33 đột biến, đo bằng PIT.\nBài học: tỷ lệ dòng được chạy cao chưa nói lên test tốt.", co=26, phu="Phần tính tiền, đo bằng PIT: cố ý sửa sai mã rồi xem test có phát hiện không")
cd = CategoryChartData(); cd.categories = ["Bộ test cũ (6 ca)", "Bộ test mới (15 ca)"]; cd.add_series("Dòng mã được chạy", (39/43, 1)); cd.add_series("Lỗi cấy vào bị phát hiện", (21/33, 1))
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Cm(1.6), Cm(3.7), Cm(18.4), Cm(13.6), cd).chart
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False; ch.font.size = Pt(15); ch.font.name = FONT; ch.font.color.rgb = CHU
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.value_axis.minimum_scale = 0; ch.value_axis.maximum_scale = 1.1
pl = ch.plots[0]; pl.gap_width = 70; pl.overlap = -6; pl.has_data_labels = True; dl = pl.data_labels; dl.number_format = "0%"; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(20); dl.font.bold = True
for se, m in zip(pl.series, (rgb("C9C2BB"), CAM)): se.format.fill.solid(); se.format.fill.fore_color.rgb = m
muc(s, 21.4, 3.9, 10.8, "Nhóm đã bổ sung", ["15 ca mới cho phần tính tiền", "Thử giảm giá 0, 10, 50%, làm tròn, hóa đơn trống, bếp chưa xong", "Pipeline báo hỏng nếu phát hiện dưới 90%"], CHU, 20, 16)

# ==== Bao tri
s = slide("Đổi thuế suất theo từng món sẽ kéo theo cả sáu mặt", C4, "Thay đổi này là giả định để minh họa phân tích tác động. Nặng nhất là yêu cầu và mã nguồn, vì công thức VAT phải tính theo từng món thay vì cả hóa đơn.\nBản nộp là 1.0.1.")
chu(s, 1.6, 3.3, 18, .9, "Phân tích tác động", 18, True)
bang(s, 1.6, 4.3, [4, 12.2, 2.6], [["Mặt", "Phải làm", "Mức"], ["Yêu cầu", "Sửa công thức VAT, cách chia tiền giảm", "Lớn"], ["Mã nguồn", "Tính thuế theo danh sách món", "Lớn"], ["Kiểm thử", "Sửa 15 ca cũ, thêm ca trộn thuế", "Vừa"], ["Dữ liệu", "Thêm cột thuế suất, gán 8% cho món cũ", "Vừa"], ["Giao diện", "Hóa đơn tách VAT theo mức", "Vừa"], ["Vận hành", "Sao lưu, nâng cấp ngoài giờ", "Nhỏ"]], 16, 1.8, dam_cot=(0,))
chu(s, 22, 3.3, 10, .9, "Kế hoạch bảo trì", 18, True)
bang(s, 22, 4.3, [4.2, 6], [["Tình huống", "Cách xử lý"], ["Khẩn cấp", "Xong trong 4 giờ"], ["Mức cao", "Xong trong 1 ngày"], ["Sao lưu", "Mỗi ngày"], ["Bản mới lỗi", "Chạy lại bản Docker cũ"], ["Mất hệ thống", "Ghi phiếu giấy"]], 16, 1.8, dam_cot=(0,))

# ==== AI
C5 = "Chương 5 · Tổng kết"
s = slide("AI giúp làm nhanh, nhưng đã sai và phải kiểm lại", C5, "Trả lời trung thực. Mỗi người chuẩn bị giải thích phần mã mình đứng tên. Thuần nói cách mình đã kiểm tra kết quả của AI.\nChi tiết ở thư mục docs/ai trong kho mã.")
muc(s, 1.6, 3.5, 9.4, "Đã dùng cho", ["Claude Code, từ 10/12", "Thực đơn, nhân viên, chatbot, VNPay, MySQL", "Docker, CI/CD, test", "Báo cáo, sơ đồ, bộ slide này"], CHU, 20, 16); muc(s, 12.2, 3.5, 9.4, "AI đã làm sai", ["Đổi giao diện làm ô ghi chú tràn khung", "Hiểu nhầm yêu cầu, xóa cả tài khoản mẫu", "Báo cáo bản đầu sai bố cục 5 chương"], rgb("B91C1C"), 20, 16); muc(s, 22.8, 3.5, 9.4, "Cách kiểm lại", ["78 test tự động, 31 test case", "Pipeline chạy ở mỗi pull request", "Tự chạy thử giao diện: phát hiện phucvu không đăng nhập được"], LUC, 20, 16)

# ==== Tong ket
s = slide("Đủ 11 yêu cầu, còn yếu ở phân công và quy trình", C5, "Nêu khuyết điểm kèm nguyên nhân. Không né phần phân công.\nPhân bổ không đều: không chia nhỏ việc theo người từ sprint 1. CI có muộn: ưu tiên chức năng trước.")
muc(s, 1.6, 3.5, 9.4, "Kết quả", ["11 trên 11 yêu cầu chức năng", "6 trên 6 yêu cầu phi chức năng", "Dựng lại bằng một lệnh", "VNPay mới chạy ở môi trường thử"], LUC, 20, 16); muc(s, 12.2, 3.5, 9.4, "Khuyết điểm", ["Việc phân bổ không đều giữa các thành viên", "Chưa duyệt chéo, CI có muộn", "Khởi động lại phải đăng nhập lại", "Chưa khảo sát nhà hàng thật"], rgb("B91C1C"), 20, 16); muc(s, 22.8, 3.5, 9.4, "Hướng mở rộng", ["Khách gọi món bằng mã QR", "Quản lý kho, tự ngừng bán khi hết nguyên liệu", "Hoàn tiền VNPay, lưu phiên ngoài bộ nhớ"], CHU, 20, 16)

# ==== Ket
s = slide("Cảm ơn thầy đã lắng nghe", ghi="Mời thầy đặt câu hỏi. Giữ sẵn ứng dụng đang chạy để mở lại khi cần.", toi=True, cao=2.2, co=44); s.shapes.title.top = Cm(6.6)
chu(s, 1.6, 9.2, 30, 1.2, "Hỏi và đáp", 24, mau=CAM); chu(s, 1.6, 16.4, 30, 1, "github.com/ThuanTOM/nhom10-quan-ly-nha-hang", 16, mau=MOT)
prs.core_properties.title = "Nhóm 10 – Phần mềm quản lý nhà hàng"; prs.core_properties.author = "Nhóm 10"
prs.save(OUT); print("so slide", len(prs.slides))
