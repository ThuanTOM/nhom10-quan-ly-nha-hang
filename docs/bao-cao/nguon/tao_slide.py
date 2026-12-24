# -*- coding: utf-8 -*-
# Sinh file thuyet trinh do an CNPM Nhom 10 (python-pptx, 16:9).
import os, sys
from PIL import Image
from pptx.oxml import parse_xml
from pptx import Presentation
from pptx.util import Cm, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

GOC = os.path.dirname(os.path.abspath(__file__))
ANH = os.path.join(GOC, "anh")
OUT = sys.argv[1]

XANH = RGBColor(0x16, 0x77, 0xFF)      # mau chu dao (Mantis)
DAM = RGBColor(0x1F, 0x29, 0x37)
XAM = RGBColor(0x6B, 0x72, 0x80)
NHAT = RGBColor(0xEE, 0xF4, 0xFF)
TRANG = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Arial"
DO = RGBColor(0xB9, 0x1C, 0x1C); LUC = RGBColor(0x04, 0x78, 0x57)

prs = Presentation()
prs.slide_width, prs.slide_height = Cm(33.867), Cm(19.05)
W, H = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]
so_trang = [0]

def chu(slide, x, y, w, h, text, size=18, bold=False, color=DAM, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Cm(0.1)
    lines = text if isinstance(text, list) else [text]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = ln
        r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = FONT
    return tb

def gach(slide, x, y, w, h, items, size=18, gap=8):
    tb = slide.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(gap)
        head, body = (it if isinstance(it, tuple) else ("", it))
        pp = p._p.get_or_add_pPr(); pp.set("marL", "300000"); pp.set("indent", "-300000")
        for x in ('<a:buClr xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:srgbClr val="1677FF"/></a:buClr>', '<a:buFont xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" typeface="Arial"/>', '<a:buChar xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" char="•"/>'): pp.append(parse_xml(x))
        if head:
            r = p.add_run(); r.text = head; r.font.bold = True; r.font.size = Pt(size); r.font.color.rgb = DAM; r.font.name = FONT
        r = p.add_run(); r.text = body; r.font.size = Pt(size); r.font.color.rgb = DO if body.startswith("[") else DAM; r.font.name = FONT
    return tb

def hop(slide, x, y, w, h, fill=NHAT, line=None):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    s.adjustments[0] = 0.06
    s.fill.solid(); s.fill.fore_color.rgb = fill
    if line: s.line.color.rgb = line; s.line.width = Pt(1)
    else: s.line.fill.background()
    s.shadow.inherit = False
    return s

def anh(slide, file, x, y, w, h, vien=True, mo_ta=None):
    path = os.path.join(ANH, file)
    iw, ih = Image.open(path).size
    k = min(w / iw, h / ih)
    nw, nh = int(iw * k), int(ih * k)
    pic = slide.shapes.add_picture(path, x + (w - nw) // 2, y + (h - nh) // 2, nw, nh)
    pic._element.nvPicPr.cNvPr.set("descr", mo_ta or slide.shapes[1].text_frame.text)
    if vien:
        pic.line.color.rgb = RGBColor(0xD1, 0xD5, 0xDB); pic.line.width = Pt(0.75)
    return pic

def slide_moi(tieu_de, phu=None, ghi_chu=None):
    s = prs.slides.add_slide(BLANK); so_trang[0] += 1
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Cm(0.5), H)
    bar.fill.solid(); bar.fill.fore_color.rgb = XANH; bar.line.fill.background()
    chu(s, Cm(1.5), Cm(0.8), Cm(30), Cm(1.6), tieu_de, 30, True, DAM)
    if phu: chu(s, Cm(1.5), Cm(2.35), Cm(30), Cm(1), phu, 15, False, XAM)
    chu(s, Cm(1.5), H - Cm(1.1), Cm(20), Cm(0.8), "Nhóm 10 – Phần mềm quản lý nhà hàng", 11, False, XAM)
    chu(s, W - Cm(3.5), H - Cm(1.1), Cm(2.5), Cm(0.8), str(so_trang[0]), 11, False, XAM, PP_ALIGN.RIGHT)
    if ghi_chu: s.notes_slide.notes_text_frame.text = ghi_chu
    return s

def bang(slide, x, y, w, rows, col_w, size=14, row_h=Cm(0.95)):
    t = slide.shapes.add_table(len(rows), len(rows[0]), x, y, w, row_h * len(rows)).table
    for i, cw in enumerate(col_w): t.columns[i].width = Cm(cw)
    for r, row in enumerate(rows):
        for c, v in enumerate(row):
            cell = t.cell(r, c); cell.text = str(v)
            cell.margin_left = cell.margin_right = Cm(0.2)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            for p in cell.text_frame.paragraphs:
                for run in p.runs:
                    run.font.size = Pt(size); run.font.name = FONT
                    run.font.bold = (r == 0); run.font.color.rgb = TRANG if r == 0 else (DO if "[" in run.text else DAM)
            cell.fill.solid(); cell.fill.fore_color.rgb = XANH if r == 0 else (NHAT if r % 2 == 0 else TRANG)
    return t


def nen_xanh():
    s = prs.slides.add_slide(BLANK); so_trang[0] += 1
    n = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H); n.fill.solid(); n.fill.fore_color.rgb = XANH; n.line.fill.background()
    return s
def the(s, x, y, w, h, dau, noi, mau=XANH, size=16):
    """The: tieu de + danh sach. Toa do theo cm."""
    hop(s, Cm(x), Cm(y), Cm(w), Cm(h)); chu(s, Cm(x+.6), Cm(y+.35), Cm(w-1.2), Cm(1.1), dau, 19, True, mau)
    gach(s, Cm(x+.5), Cm(y+1.6), Cm(w-1), Cm(h-1.8), noi, size, 9 if size > 15 else 6)
def so_lon(s, x, y, w, so, nhan, mau=XANH):
    hop(s, Cm(x), Cm(y), Cm(w), Cm(4), mau); chu(s, Cm(x), Cm(y+.35), Cm(w), Cm(1.9), so, 34, True, TRANG, PP_ALIGN.CENTER); chu(s, Cm(x+.2), Cm(y+2.35), Cm(w-.4), Cm(1.4), nhan, 14, False, TRANG, PP_ALIGN.CENTER)

# 1
s = nen_xanh()
chu(s, Cm(2), Cm(1.5), Cm(30), Cm(1), "TRƯỜNG ĐẠI HỌC CÔNG NGHỆ TP. HCM (HUTECH) – KHOA CÔNG NGHỆ THÔNG TIN", 14, True, TRANG)
chu(s, Cm(2), Cm(2.4), Cm(30), Cm(1), "Đồ án môn học Công nghệ phần mềm (CMP101)", 16, False, TRANG)
chu(s, Cm(2), Cm(5.2), Cm(30), Cm(2.5), "PHẦN MỀM QUẢN LÝ NHÀ HÀNG", 46, True, TRANG)
chu(s, Cm(2), Cm(7.9), Cm(30), Cm(1.2), "Mở bàn, gọi món, bếp, thanh toán và báo cáo trên một ứng dụng web", 20, False, TRANG)
chu(s, Cm(2), Cm(11), Cm(30), Cm(4), ["Nhóm 10", "Lương Trí Thuần – 2410060364", "Trương Thế Tài – 2410060393", "Trần Vũ Luân – 2410060399", "GVHD: ThS. Nguyễn Hữu Trung"], 17, False, TRANG)
chu(s, Cm(2), H - Cm(1.8), Cm(30), Cm(1), "TP. Hồ Chí Minh, 12/2026", 13, False, TRANG)
s.notes_slide.notes_text_frame.text = "Chào thầy. Nhóm 10 trình bày phần mềm quản lý nhà hàng. Giới thiệu từng thành viên."
# 2
s = slide_moi("Nội dung trình bày", "Theo 5 chương của báo cáo")
for i, (m, n) in enumerate([("Hiện trạng và yêu cầu", "Quy trình giấy, quy định, 11 yêu cầu, Scrum"), ("Mô hình hóa yêu cầu", "DFD, use case, tuần tự"), ("Thiết kế", "Kiến trúc C4, dữ liệu, xử lý"), ("Cài đặt, thử nghiệm, phát hành", "Demo, CI/CD, kiểm thử, bảo trì"), ("Tổng kết", "Kết quả, ưu khuyết điểm, khai báo AI")]):
    y = 3.9 + i*2.6; o = hop(s, Cm(3), Cm(y), Cm(1.8), Cm(1.8), XANH); chu(s, Cm(3), Cm(y), Cm(1.8), Cm(1.8), str(i+1), 22, True, TRANG, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE)
    chu(s, Cm(5.6), Cm(y-.1), Cm(25), Cm(1.1), m, 22, True); chu(s, Cm(5.6), Cm(y+.95), Cm(25), Cm(.9), n, 15, False, XAM)
# 3
s = slide_moi("Làm bằng giấy hay sai khi chuyển phiếu, cộng tiền", "Chương 1 – Hiện trạng: nhà hàng giả định, 12 bàn, 3 khu vực", "Nói rõ đây là nhà hàng giả định, nhóm chưa khảo sát nơi có thật. Đi theo sáu bước, nhấn vào bước 3 và bước 5.")
bang(s, Cm(1.5), Cm(3.8), Cm(31), [["Bước", "Người làm", "Việc đang làm", "Chỗ hay sai"], ["1", "Phục vụ", "Tìm bàn trống, mời khách ngồi", "Khu vực xa phải đi tới mới biết"], ["2", "Phục vụ", "Ghi món vào phiếu hai liên", "Chữ khó đọc, ghi món đã hết"], ["3", "Phục vụ", "Mang phiếu vào bếp và ra quầy", "Thất lạc, hai liên không khớp khi gọi thêm"], ["4", "Bếp", "Nấu theo thứ tự phiếu", "Phiếu lẫn nhau, món gọi trước ra sau"], ["5", "Thu ngân", "Tra giá, cộng tiền, viết hóa đơn", "Sai giá, sót món, nhầm giảm giá và VAT"], ["6", "Quản lý", "Cộng sổ doanh thu cuối ngày", "Chỉ có số liệu sau giờ đóng cửa"]], [2.2, 4, 11.8, 13], 16, Cm(1.7))
# 4
s = slide_moi("12 quy định và 7 công thức chi phối toàn bộ phần mềm", "Chương 1 – Quy định ràng buộc và công thức tính", "Thầy có thể hỏi vì sao VAT tính sau giảm giá: khách chỉ chịu thuế trên số tiền thực trả. Tính lại ví dụ ngay trên slide.")
the(s, 1.5, 3.7, 15.2, 13.6, "Quy định quan trọng", ["Mỗi bàn tối đa một hóa đơn đang phục vụ (QĐ2)", "Giá món chốt lúc gọi, 1–50 phần mỗi lần (QĐ4)", "Chỉ xóa món khi bếp chưa làm (QĐ5)", "Trạng thái món đi một chiều (QĐ6)", "Giảm giá từ 0% đến 50% (QĐ7)", "Bếp xong hết mới thanh toán (QĐ8)", "VNPay: đúng chữ ký, đúng tiền, ghi một lần (QĐ12)"], size=20)
chu(s, Cm(17.3), Cm(3.7), Cm(15), Cm(1), "Ví dụ: 2 phở bò + 1 bò lúc lắc, giảm 10%", 18, True)
bang(s, Cm(17.3), Cm(5), Cm(15.2), [["Công thức", "Kết quả"], ["Thành tiền phở bò = 2 × 55.000", "110.000 đ"], ["Tạm tính = 110.000 + 120.000", "230.000 đ"], ["Tiền giảm = tạm tính × 10%", "23.000 đ"], ["VAT = (tạm tính − giảm) × 8%", "16.560 đ"], ["Tổng = tạm tính − giảm + VAT", "223.560 đ"]], [10.7, 4.5], 16, Cm(1.5))
chu(s, Cm(17.3), Cm(14.6), Cm(15.2), Cm(2), "Ví dụ này trùng với test case TC-TT-02 và TC-TT-05.", 15, False, XAM)
# 5
s = slide_moi("11 yêu cầu chức năng, 6 yêu cầu phi chức năng đo được", "Chương 1 – Yêu cầu", "Sáu yêu cầu bắt buộc tạo thành một lượt phục vụ trọn vẹn. Số đo NFR-01 lấy trên máy phát triển với H2, chưa đại diện cho máy chủ thật.")
the(s, 1.5, 3.7, 10, 7, "Bắt buộc", ["REQ-01 Đăng nhập, phân quyền", "REQ-02 Sơ đồ bàn, mở bàn", "REQ-03 Gọi món", "REQ-04 Bếp", "REQ-05 Thanh toán", "REQ-06 Báo cáo"], size=14)
the(s, 1.5, 11, 10, 6.4, "Nên có / có thể có", ["REQ-07 Khu vực, bàn", "REQ-08 Thực đơn", "REQ-09 Nhân viên", "REQ-10 VNPay", "REQ-11 Chatbot (có thể có)"], size=14)
bang(s, Cm(12.2), Cm(3.7), Cm(20.3), [["Mã", "Yêu cầu", "Kết quả"], ["NFR-01", "p95 ≤ 500 ms với 10 người dùng", "27 ms, 0 lỗi / 800 lượt"], ["NFR-02", "Khóa tài khoản là mất phiên ngay", "Đạt, trả 401"], ["NFR-03", "Sai lệch 0 đồng; VNPay ghi nhận 1 lần", "Đạt"], ["NFR-04", "Món mới hiện ở bếp trong 5 giây", "Đạt"], ["NFR-05", "Dựng bằng 1 lệnh, tối đa 5 phút", "1 phút 24 giây"], ["NFR-06", "Test phát hiện ≥ 90% đột biến phần tiền", "100%"]], [2.7, 10.6, 7], 15, Cm(1.9))
# 6
s = slide_moi("Nhóm chọn Scrum vì yêu cầu thay đổi giữa chừng", "Chương 1 – 6 epic, 3 sprint", "Vì sao không thác nước: chatbot và VNPay thêm ở sprint 2, giao diện làm lại hai lần. Nói thật về phân bổ công việc: phần lớn mã do Thuần làm. Luân tự nói phần của mình.")
bang(s, Cm(1.5), Cm(3.6), Cm(31), [["Sprint", "Thời gian", "Mục tiêu", "Kết quả"], ["1", "19/11 – 09/12", "Đăng nhập, bàn, gọi món, bếp, thanh toán, báo cáo", "12 việc, 55 điểm"], ["2", "10/12 – 17/12", "Danh mục, chatbot, VNPay, MySQL, Codespaces, giao diện", "12 việc, 47 điểm"], ["3", "18/12 – 31/12", "Kiểm thử, Docker, CI/CD, báo cáo, demo", "Đang thực hiện"]], [2.4, 5, 17, 6.6], 15, Cm(1.25))
bang(s, Cm(1.5), Cm(9.5), Cm(31), [["Thành viên", "Vai trò", "Việc được phân công"], ["Lương Trí Thuần", "Trưởng nhóm (PM)", "Backlog, backend, frontend, chatbot, VNPay, kiểm thử, Docker, CI/CD, báo cáo; có dùng AI"], ["Trương Thế Tài", "Lập trình viên (DEV)", "Giao diện nền tối, biểu đồ doanh thu, Tổng quan (KAN-46)"], ["Trần Vũ Luân", "Phân tích nghiệp vụ (BA)", "Khảo sát yêu cầu, làm tài liệu"]], [5.5, 7, 18.5], 15, Cm(1.75))
# 7
s = slide_moi("DFD mức 0: bốn vai trò và VNPay trao đổi với hệ thống", "Chương 2 – Mô hình luồng dữ liệu", "Đi từng tác nhân: gửi gì vào, nhận gì ra.")
anh(s, "dfd_muc0.png", Cm(3), Cm(3.4), Cm(28), Cm(14), False)
# 8
s = slide_moi("DFD mức 1: kho HoaDon là nơi các tiến trình gặp nhau", "Chương 2 – 8 tiến trình, khớp với DFD từng yêu cầu ở mục 2.1", "Kho Ban vẽ hai lần để tránh đường cắt. Tiến trình 7 gộp REQ-07, 08, 09. Chatbot chỉ đọc nên không vẽ. PhienDangNhap nằm trong RAM, không phải bảng.")
anh(s, "dfd_muc1.png", Cm(3), Cm(3.3), Cm(28), Cm(14.4), False)
# 9
s = slide_moi("Mỗi vai trò chỉ thấy và gọi được chức năng của mình", "Chương 2 – Biểu đồ use case", "Quản lý cũng làm được việc của ba vai trò còn lại; hình chỉ nối phần riêng để giảm đường nối.")
anh(s, "sd_use_case.png", Cm(1.5), Cm(3.3), Cm(20.5), Cm(14.3), False)
the(s, 22.6, 3.6, 9.9, 13.6, "Vai trò", [("Phục vụ: ", "bàn, gọi món"), ("Bếp: ", "món chờ, đổi trạng thái"), ("Thu ngân: ", "thêm thanh toán, in hóa đơn"), ("Quản lý: ", "tất cả, thêm báo cáo và danh mục"), ("Sai vai trò: ", "máy chủ trả 403, không chỉ ẩn menu")], size=19)
# 10
s = slide_moi("Một lượt phục vụ đi qua 12 bước", "Chương 2 – Biểu đồ tuần tự", "Đây cũng là kịch bản demo. Bước 7 bếp hỏi lại mỗi 5 giây.")
anh(s, "sd_tuan_tu.png", Cm(2), Cm(3.3), Cm(30), Cm(14.4), False)
# 11
s = slide_moi("Kiến trúc một máy chủ, chia ba tầng", "Chương 3 – Sơ đồ C4 mức container và các quyết định", "Mỗi quyết định đều có cái giá phải trả, xem Bảng 3.3 trong báo cáo. Ví dụ phiên trong RAM thì khởi động lại phải đăng nhập lại.")
anh(s, "sd_c4.png", Cm(1.3), Cm(3.5), Cm(17), Cm(13.8), False)
bang(s, Cm(18.8), Cm(3.9), Cm(13.8), [["Chọn", "Loại", "Vì"], ["Một máy chủ", "Microservice", "Gọi món, thanh toán chung một giao dịch"], ["Hỏi lại 5 giây", "WebSocket", "Đủ kịp thời, ít mã hơn"], ["Phiên trong RAM", "JWT", "Khóa là mất quyền ngay"], ["Chép giá lúc gọi", "Tra giá hiện tại", "Đổi giá không sai hóa đơn cũ"], ["Chatbot theo luật", "AI trả phí", "Không tốn phí, không gửi dữ liệu ra ngoài"]], [4, 3.8, 6], 14, Cm(2.1))
# 12
s = slide_moi("7 bảng, hóa đơn ở trung tâm", "Chương 3 – Thiết kế dữ liệu (MySQL 8; H2 khi thử)", "ChiTietHoaDon giữ tên và giá lúc gọi. NhanVien không nối khóa ngoại: hóa đơn chép họ tên. GiaoDichVnPay giữ mã hóa đơn để đối soát.")
anh(s, "sd_erd.png", Cm(2), Cm(3.3), Cm(30), Cm(14.4), False)
# 13
s = slide_moi("Thanh toán: kiểm tra đủ điều kiện rồi mới tính tiền", "Chương 3 – Thiết kế xử lý XL-05", "Toàn bộ nằm trong một giao dịch CSDL: lỗi giữa chừng thì hóa đơn và bàn đều giữ nguyên.")
anh(s, "xl05.png", Cm(3), Cm(3.4), Cm(28), Cm(6.6), False)
the(s, 1.5, 10.3, 15.2, 7, "Từ chối khi", ["Hóa đơn đã đóng (409) hoặc chưa có món (400)", "Còn món bếp chưa làm xong (409)", "Giảm giá ngoài 0–50% (400)", "Hình thức thanh toán không hợp lệ (400)"], DO)
the(s, 17.3, 10.3, 15.2, 7, "Khi hợp lệ", ["Tính theo CT2 đến CT5, làm tròn đến đồng", "Ghi tiền, thu ngân, giờ ra vào hóa đơn", "Trả bàn về trống", "VNPay dùng lại đúng xử lý này"], LUC)
def demo(td, phu, a1, c1, a2, c2, ghi):
    s = slide_moi(td, phu, ghi)
    for x, a, c in ((1.5, a1, c1), (17.2, a2, c2)): anh(s, a, Cm(x), Cm(3.8), Cm(15.3), Cm(8.7), mo_ta=c); chu(s, Cm(x), Cm(12.7), Cm(15.3), Cm(.9), c, 15, True, DAM, PP_ALIGN.CENTER)
    hop(s, Cm(1.5), Cm(14.1), Cm(31), Cm(3.2)); chu(s, Cm(2.1), Cm(14.3), Cm(29.8), Cm(2.8), ["Thao tác khi demo", ghi], 16)
    s.shapes[-1].text_frame.paragraphs[0].runs[0].font.bold = True; s.shapes[-1].text_frame.paragraphs[0].runs[0].font.color.rgb = XANH
demo("Demo 1: Đăng nhập, xem tổng quan", "Chương 4 – Menu hiện theo vai trò", "01_dang_nhap.jpg", "Đăng nhập", "16_tong_quan.jpg", "Tổng quan 7 ngày của Quản lý", "Đăng nhập quanly. Sau đó đăng nhập phucvu để thấy menu ít hơn.")
demo("Demo 2: Mở bàn, gọi món", "Chương 4 – Bàn có khách tô cam, kèm tạm tính và số món chờ", "02_so_do_ban.jpg", "Sơ đồ bàn theo khu vực", "03_goi_mon.jpg", "Bàn 1: tạm tính 190.000 đ, ghi chú “Ít cay”", "Vai phucvu: mở một bàn trống, gọi 2 phở bò và 1 bò lúc lắc.")
demo("Demo 3: Bếp làm món, thu ngân tính tiền", "Chương 4 – Bếp chưa xong thì không thanh toán được", "04_bep.jpg", "Bếp: 3 món chờ, 2 món đang làm", "06_thanh_toan.jpg", "Bàn 5: 230.000 + VAT 18.400 = 248.400 đ", "Thử thanh toán khi bếp chưa xong để thấy câu từ chối, rồi cho bếp bấm Xong và thanh toán lại.")
demo("Demo 4: VNPay và báo cáo doanh thu", "Chương 4 – VNPay chạy trên môi trường thử", "14_vnpay_sandbox.png", "VNPay thành công: hóa đơn #4, 270.000 đ", "05_bao_cao.jpg", "Báo cáo 17–23/12: 1 hóa đơn, 277.020 đ", "Thu ngân chọn VNPay, trả bằng thẻ thử, quay về màn hình kết quả. Quản lý mở Báo cáo, chọn 7 ngày.")
demo("Demo 5: Quản trị và chatbot", "Chương 4 – Chatbot trả lời bằng dữ liệu thật, tôn trọng phân quyền", "09_nhan_vien.jpg", "Quản lý nhân viên, khóa tài khoản", "10_chatbot.jpg", "Chatbot trả lời giá món, doanh thu", "Chỉ Quản lý hỏi được doanh thu. Thử hỏi bằng vai phucvu để thấy bị từ chối.")
# 19
s = slide_moi("Pipeline tự kiểm mã và dựng lại bằng Docker", "Chương 4 – Git, CI/CD, Docker", "Pipeline có từ PR #37 (nhánh này gồm cả #35, #36). Lần chạy đầu đạt cả ba việc, 2 phút 26 giây. Nói thật: các PR được gộp mà chưa có lượt duyệt của thành viên khác. Việc phát hành chỉ chạy khi có thẻ phiên bản.")
anh(s, "sd_quy_trinh_git_cat.png", Cm(1.5), Cm(4.4), Cm(31), Cm(4), False)
for i, (a, b) in enumerate((("40 giây", "Backend: test, thử đột biến"), ("32 giây", "Frontend: ESLint, build"), ("1 phút 24", "Docker: dựng và gọi thử 5 bước"))): so_lon(s, 1.5+i*7.1, 10.2, 6.7, a, b)
the(s, 23, 10.2, 9.5, 7.1, "Chạy trên máy khác", ["git clone …", "docker compose up -d --build", "Mở localhost:5173"], size=13)
chu(s, Cm(1.5), Cm(14.7), Cm(20.8), Cm(2.4), ["Tổng thời gian pipeline: 2 phút 26 giây (PR #37).", "Hạn chế: các PR chưa có lượt duyệt của thành viên khác."], 16)
# 20
s = slide_moi("78 test tự động và 31 test case đều đạt", "Chương 4 – Thử nghiệm, chạy ngày 24/12/2026", "78 = 72 ca đơn vị và tích hợp + 6 ca API. 31 test case chạy bằng script gọi API của máy chủ thật. Chưa có test giao diện tự động và test tải trên MySQL.")
so_lon(s, 1.5, 3.6, 7.3, "78 / 78", "ca tự động (JUnit, MockMvc)"); so_lon(s, 9.2, 3.6, 7.3, "31 / 31", "test case gọi qua API")
bang(s, Cm(1.5), Cm(8.3), Cm(15), [["Test case tiêu biểu", "Kết quả thực tế"], ["Mở bàn đang có khách", "409 “Bàn 1 đang có khách”"], ["Thanh toán khi bếp chưa xong", "409, từ chối"], ["Giảm giá 60%", "400 “Giảm giá từ 0 đến 50%”"], ["Giảm giá 10% trên 230.000", "Tổng 223.560"], ["Khóa tài khoản đang dùng", "401 với phiên cũ"]], [7.2, 7.8], 14, Cm(1.45))
chu(s, Cm(17.3), Cm(3.5), Cm(15), Cm(1), "Lỗi đã ghi nhận", 19, True)
bang(s, Cm(17.3), Cm(4.8), Cm(15.2), [["Lỗi", "Tình trạng"], ["KAN-43 Ô ghi chú tràn khung", "Đã đóng"], ["KAN-44 Chữ trên nút viết hoa", "Đã đóng"], ["KAN-45 Codespaces báo 502", "Đã đóng"], ["KAN-46 Nút Xóa bị che", "Đã sửa, PR #29"], ["Hóa đơn tự biến mất sau khi thu tiền", "Đã sửa, bản 1.0.1"], ["Nút chatbot che nút góc phải dưới khi màn hình thấp", "Còn mở"]], [10.7, 4.5], 14, Cm(1.6))
# 21
s = slide_moi("Test cũ chạy qua gần hết dòng mã vẫn bỏ lọt 12 lỗi cấy vào", "Chương 4 – Test khóa hành vi phần tính tiền, thử đột biến bằng PIT", "Đột biến là cố ý sửa sai mã rồi xem test có báo không. Bài học: tỷ lệ dòng được chạy cao chưa nói lên test tốt.")
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION
cd = CategoryChartData(); cd.categories = ["Bộ test cũ (6 ca)", "Test khóa hành vi (15 ca)"]; cd.add_series("Dòng mã được chạy", (39/43, 1)); cd.add_series("Đột biến bị phát hiện", (21/33, 1))
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Cm(1.5), Cm(3.5), Cm(18.5), Cm(13.8), cd).chart
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False; ch.font.size = Pt(15); ch.font.name = FONT; ch.font.color.rgb = DAM
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.value_axis.minimum_scale = 0; ch.value_axis.maximum_scale = 1.1
pl = ch.plots[0]; pl.gap_width = 70; pl.overlap = -8; pl.has_data_labels = True; pl.data_labels.number_format = "0%"; pl.data_labels.number_format_is_linked = False; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END; pl.data_labels.font.size = Pt(18); pl.data_labels.font.bold = True
for se, m in zip(pl.series, (RGBColor(0x9C, 0xA3, 0xAF), XANH)): se.format.fill.solid(); se.format.fill.fore_color.rgb = m
the(s, 20.8, 3.7, 11.7, 13.4, "Cách làm", [("Đo bộ cũ: ", "39/43 dòng được chạy nhưng chỉ bắt 21/33 đột biến"), ("Viết 15 ca khóa hành vi: ", "mức giảm 0, 10, 50%; làm tròn; hóa đơn trống; bếp chưa xong"), ("Đo lại: ", "33/33 đột biến, 43/43 dòng"), ("Giữ mức: ", "pipeline báo hỏng nếu dưới 90%")], size=20)
# 22
s = slide_moi("Đổi thuế suất theo món sẽ ảnh hưởng cả sáu mặt", "Chương 4 – Phát hành, bảo trì và phân tích tác động", "Thay đổi này là giả định để minh họa phân tích tác động. Khẩn cấp: phản hồi 30 phút, xử lý 4 giờ; dự phòng bằng phiếu giấy. Bản nộp 1.0.0, kiểm tra thẻ v1.0.0 đã gắn chưa trước khi trình bày.")
bang(s, Cm(1.5), Cm(3.6), Cm(19.5), [["Mặt", "Ảnh hưởng", "Mức"], ["Yêu cầu", "Sửa công thức VAT, cách chia tiền giảm", "Lớn"], ["Mã nguồn", "tinhTien nhận danh sách món; thêm thueSuat", "Lớn"], ["Kiểm thử", "Sửa 15 test khóa hành vi, thêm ca trộn thuế", "Vừa"], ["Dữ liệu", "Thêm cột, gán 8% cho món cũ", "Vừa"], ["Giao diện", "Hóa đơn tách VAT theo mức", "Vừa"], ["Vận hành", "Sao lưu, nâng cấp ngoài giờ, bản 1.1.0", "Nhỏ"]], [3.5, 13.2, 2.8], 15, Cm(1.9))
the(s, 21.6, 3.6, 10.9, 13.4, "Kế hoạch bảo trì", [("Phiên bản: ", "CHÍNH.PHỤ.VÁ, bản nộp 1.0.1"), ("Khẩn cấp: ", "phản hồi 30 phút, xong trong 4 giờ"), ("Cao: ", "xong trong 1 ngày"), ("Sao lưu: ", "mỗi ngày, thử khôi phục mỗi tháng"), ("Bản mới lỗi: ", "chạy lại ảnh Docker cũ"), ("Mất hệ thống: ", "ghi phiếu giấy")], size=18)
# 23
s = slide_moi("Khai báo sử dụng AI", "Chi tiết ở thư mục docs/ai trong kho mã", "Trả lời trung thực. Mỗi người chuẩn bị giải thích phần mã mình đứng tên. Thuần nói cách mình đã kiểm tra kết quả của AI.")
the(s, 1.5, 3.7, 10, 13.4, "Đã dùng vào việc gì", ["Công cụ: Claude Code (Opus 5.5, 5.6), từ 10/12", "Thực đơn, nhân viên, chatbot, VNPay, MySQL", "Docker, CI/CD, test API, test khóa hành vi", "Báo cáo, sơ đồ và bộ slide này"], XANH, 19)
the(s, 12, 3.7, 10, 13.4, "AI đã làm sai", ["Chatbot có chế độ AI trả phí, nhóm bỏ ở KAN-24", "Đổi giao diện làm ô ghi chú tràn khung, chữ nút viết hoa", "Hiểu nhầm yêu cầu, xóa cả tài khoản mẫu; trả lại ở PR #31", "Báo cáo bản đầu sai bố cục 5 chương"], DO, 19)
the(s, 22.5, 3.7, 10, 13.4, "Cách phát hiện, kiểm lại", ["78 test tự động, 31 test case", "Pipeline: test, ESLint, dựng Docker", "Chạy thử giao diện: thấy phucvu không đăng nhập được"], LUC, 19)
# 24
s = slide_moi("Đủ 11 yêu cầu, còn yếu ở phân công và quy trình", "Chương 5 – Tổng kết", "Nêu khuyết điểm kèm nguyên nhân. Không né phần phân công.")
the(s, 1.5, 3.7, 10, 13.4, "Kết quả", ["6/6 yêu cầu bắt buộc, 5/5 yêu cầu còn lại", "VNPay mới chạy trên môi trường thử", "6/6 yêu cầu phi chức năng đạt mức đề ra", "Phần tính tiền có test khóa hành vi", "Dựng lại bằng một lệnh"], LUC, 19)
the(s, 12, 3.7, 10, 13.4, "Khuyết điểm, vì sao", [("Việc phân bổ không đều: ", "không chia nhỏ theo người từ sprint 1"), ("Chưa duyệt chéo, CI có muộn: ", "ưu tiên chức năng trước"), ("Khởi động lại phải đăng nhập lại: ", "phiên trong RAM"), ("Chưa khảo sát nhà hàng thật, ", "chưa test tải trên MySQL")], DO, 19)
the(s, 22.5, 3.7, 10, 13.4, "Hướng mở rộng", [("Gọi món bằng mã QR: ", "khách tự chọn, phục vụ xác nhận"), ("Quản lý kho: ", "tự ngừng bán khi hết nguyên liệu"), ("Trước khi dùng thật: ", "hoàn tiền VNPay, lưu phiên ngoài bộ nhớ")], XANH, 19)
# 25
s = nen_xanh()
chu(s, Cm(2), Cm(6), Cm(30), Cm(3), "CẢM ƠN THẦY ĐÃ LẮNG NGHE", 44, True, TRANG, PP_ALIGN.CENTER)
chu(s, Cm(2), Cm(9.3), Cm(30), Cm(1.5), "Hỏi – đáp", 26, False, TRANG, PP_ALIGN.CENTER)
chu(s, Cm(2), Cm(13), Cm(30), Cm(1.2), "github.com/ThuanTOM/nhom10-quan-ly-nha-hang", 18, False, TRANG, PP_ALIGN.CENTER)
prs.core_properties.title = "Nhóm 10 – Phần mềm quản lý nhà hàng"; prs.core_properties.author = "Nhóm 10"
prs.save(OUT); print("so slide", len(prs.slides))
