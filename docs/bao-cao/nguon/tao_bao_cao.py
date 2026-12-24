# -*- coding: utf-8 -*-
# Sinh bao cao do an CNPM Nhom 10 dang .docx (python-docx). Muc luc, danh muc hinh
# va so trang la truong (field) - Word COM se cap nhat khi xuat PDF.
import os, sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

GOC = os.path.dirname(os.path.abspath(__file__))
ANH = os.path.join(GOC, "anh")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(GOC, "BaoCao.docx")

doc = Document()
FONT = "Times New Roman"

# ---------------- Trang & kieu chu ----------------
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin = sec.bottom_margin = Cm(2)
sec.left_margin, sec.right_margin = Cm(3), Cm(2)
sec.different_first_page_header_footer = True

def dat_font(style, size, bold=None, italic=None, color=None):
    style.font.name = FONT
    style.font.size = Pt(size)
    rpr = style.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts"); rpr.append(rf)
    for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rf.set(qn(k), FONT)
    for a in ("w:asciiTheme", "w:hAnsiTheme", "w:eastAsiaTheme", "w:cstheme"):
        if rf.get(qn(a)) is not None:
            del rf.attrib[qn(a)]
    if bold is not None: style.font.bold = bold
    if italic is not None: style.font.italic = italic
    style.font.color.rgb = color or RGBColor(0, 0, 0)

st = doc.styles
dat_font(st["Normal"], 13)
pf = st["Normal"].paragraph_format
pf.line_spacing = 1.3; pf.space_after = Pt(6); pf.space_before = Pt(0)
pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

for name, size, before, after in (("Heading 1", 16, 0, 18), ("Heading 2", 14, 12, 6), ("Heading 3", 13, 8, 4)):
    s = st[name]
    dat_font(s, size, bold=True, italic=(name == "Heading 3"))
    s.paragraph_format.space_before = Pt(before); s.paragraph_format.space_after = Pt(after)
    s.paragraph_format.line_spacing = 1.3
    s.paragraph_format.keep_with_next = True
st["Heading 1"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
st["Heading 1"].paragraph_format.page_break_before = True

for name in ("List Bullet", "List Number"):
    dat_font(st[name], 13)
    st[name].paragraph_format.line_spacing = 1.25
    st[name].paragraph_format.space_after = Pt(3)

def kieu_moi(ten, size, italic=False, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER):
    s = st.add_style(ten, WD_STYLE_TYPE.PARAGRAPH)
    s.base_style = st["Normal"]
    dat_font(s, size, bold=bold, italic=italic)
    s.paragraph_format.alignment = align
    s.paragraph_format.space_before = Pt(2); s.paragraph_format.space_after = Pt(10)
    s.paragraph_format.line_spacing = 1.15
    return s
kieu_moi("ChuThichHinh", 12, italic=True)
s = kieu_moi("ChuThichBang", 12, italic=True); s.paragraph_format.keep_with_next = True
s.paragraph_format.space_before = Pt(8); s.paragraph_format.space_after = Pt(4)
s = kieu_moi("TieuDeKhongSo", 16, bold=True); s.paragraph_format.page_break_before = True
s = kieu_moi("O_Bang", 11, align=WD_ALIGN_PARAGRAPH.LEFT)
s.paragraph_format.space_before = Pt(1); s.paragraph_format.space_after = Pt(1); s.paragraph_format.line_spacing = 1.1
s = kieu_moi("Code", 10, align=WD_ALIGN_PARAGRAPH.LEFT)
s.font.name = "Consolas"; s.element.rPr.rFonts.set(qn("w:ascii"), "Consolas"); s.element.rPr.rFonts.set(qn("w:hAnsi"), "Consolas")
s.paragraph_format.space_after = Pt(0); s.paragraph_format.space_before = Pt(0); s.paragraph_format.line_spacing = 1.0

# ---------------- Ham tien ich ----------------
import re, json
from docx.enum.text import WD_COLOR_INDEX
def rich(p, text):
    """Phan trong [[...]] la cho nhom phai tu dien: to vang de khong bo sot."""
    rs = []
    for k, m in enumerate(re.split(r"\[\[(.*?)\]\]", text)):
        if m:
            r = p.add_run(m); rs.append(r)
            if k % 2: r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    return rs or [p.add_run("")]

def them_truong(p, lenh, cho_san=""):
    r = p.add_run(); f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), "begin"); r._r.append(f)
    r = p.add_run(); t = OxmlElement("w:instrText"); t.set(qn("xml:space"), "preserve"); t.text = lenh; r._r.append(t)
    r = p.add_run(); f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), "separate"); r._r.append(f)
    p.add_run(cho_san)
    r = p.add_run(); f = OxmlElement("w:fldChar"); f.set(qn("w:fldCharType"), "end"); r._r.append(f)

def P(text="", bold_head=None, align=None, italic=False, size=None, space_after=None, indent=True):
    p = doc.add_paragraph()
    if bold_head:
        p.add_run(bold_head).bold = True
    for r in rich(p, text):
        r.italic = italic
        if size: r.font.size = Pt(size)
    if align is not None: p.alignment = align
    if indent and align is None: p.paragraph_format.first_line_indent = Cm(1)
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    return p

def B(items, style="List Bullet"):
    for it in items:
        p = doc.add_paragraph(style=style)
        if isinstance(it, tuple):
            p.add_run(it[0]).bold = True; rich(p, it[1])
        else:
            rich(p, it)

def H1(t): return doc.add_heading(t, 1)
def H2(t): return doc.add_heading(t, 2)
def H3(t): return doc.add_heading(t, 3)

def to_nen(cell, mau):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), mau); tcPr.append(sh)

def BANG(chu_thich, tieu_de, dong, rong=None):
    _kiem(_b, "Bảng", chu_thich)
    doc.add_paragraph(chu_thich, style="ChuThichBang")
    t = doc.add_table(rows=1, cols=len(tieu_de)); t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(tieu_de):
        c = t.rows[0].cells[i]; c.text = ""
        p = c.paragraphs[0]; p.style = st["O_Bang"]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(h).bold = True; to_nen(c, "D9D9D9")
    # lap lai hang tieu de khi bang qua trang
    trPr = t.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); th.set(qn("w:val"), "true"); trPr.append(th)
    for d in dong:
        row = t.add_row(); rp = row._tr.get_or_add_trPr(); cs = OxmlElement("w:cantSplit"); cs.set(qn("w:val"), "true"); rp.append(cs)
        cells = row.cells
        for i, v in enumerate(d):
            cells[i].text = ""; p = cells[i].paragraphs[0]; p.style = st["O_Bang"]
            if isinstance(v, tuple):
                p.add_run(v[0]).bold = True
            else:
                rich(p, str(v))
    if rong:
        for row in t.rows:
            for i, w in enumerate(rong):
                row.cells[i].width = Cm(w)
    if len(dong) <= 9:  # bang ngan: giu tron tren mot trang
        for row in t.rows[:-1]:
            for c in row.cells:
                for p in c.paragraphs: p.paragraph_format.keep_with_next = True
    q = doc.add_paragraph(); q.paragraph_format.space_after = Pt(0); q.paragraph_format.line_spacing = 0.7
    return t

_h, _b = {}, {}
def _kiem(d, loai, ct):
    c, n = re.match(loai + r" (\w+)\.(\d+)\.", ct).groups(); assert int(n) == d.get(c, 0) + 1, ct; d[c] = int(n)
def HINH(file, chu_thich, rong=14.5):
    _kiem(_h, "Hình", chu_thich)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.keep_with_next = True; p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.0
    p.add_run().add_picture(os.path.join(ANH, file), width=Cm(rong))
    doc.add_paragraph(chu_thich, style="ChuThichHinh")

def CODE(text):
    for line in text.strip("\n").split("\n"):
        p = doc.add_paragraph(style="Code"); p.add_run(line if line else " ")

def ngat_trang():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# ================= BIA =================
def bia_dong(t, size=13, bold=False, space=0):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space); p.paragraph_format.line_spacing = 1.2
    r = p.add_run(t); r.bold = bold; r.font.size = Pt(size)
bia_dong("BỘ GIÁO DỤC VÀ ĐÀO TẠO", 13, True)
bia_dong("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ TP. HỒ CHÍ MINH (HUTECH)", 13, True)
bia_dong("KHOA CÔNG NGHỆ THÔNG TIN", 13, True, 80)
bia_dong("BÁO CÁO ĐỒ ÁN MÔN HỌC", 18, True, 6)
bia_dong("CÔNG NGHỆ PHẦN MỀM (CMP101)", 15, True, 50)
bia_dong("ĐỀ TÀI", 14, False, 6)
bia_dong("PHẦN MỀM QUẢN LÝ NHÀ HÀNG", 24, True, 70)
tb = doc.add_table(rows=0, cols=2); tb.alignment = WD_TABLE_ALIGNMENT.CENTER
for a, b in (("Giảng viên hướng dẫn:", "ThS. Nguyễn Hữu Trung"), ("Nhóm thực hiện:", "Nhóm 10"),
             ("Lương Trí Thuần", "MSSV: 2410060364"), ("Trương Thế Tài", "MSSV: 2410060393"), ("Trần Vũ Luân", "MSSV: 2410060399")):
    c = tb.add_row().cells; c[0].text = a; c[1].text = b
    for cc in c: cc.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT; cc.paragraphs[0].paragraph_format.space_after = Pt(2)
    c[0].paragraphs[0].runs[0].bold = True; c[0].width = Cm(6); c[1].width = Cm(9)
for _ in range(7): doc.add_paragraph().paragraph_format.space_after = Pt(0)
bia_dong("TP. Hồ Chí Minh, tháng 12 năm 2026")

# ================= PHAN DAU (so La Ma) =================
doc.add_section(WD_SECTION.NEW_PAGE)
p = doc.add_paragraph("BẢNG PHÂN CÔNG", style="TieuDeKhongSo"); p.paragraph_format.page_break_before = False
P("Bảng ghi việc được phân công cho từng thành viên. Khi thực hiện, phần lớn mã nguồn và tài liệu do Lương Trí Thuần làm; đánh giá về điểm này nằm ở mục 5.2.")
BANG("Bảng 0.1. Phân công công việc", ["Thành viên", "Vai trò", "Việc được phân công"], [
    ("Lương Trí Thuần\n2410060364", "Trưởng nhóm (PM)", "Lập backlog và sprint; lập trình backend, frontend, chatbot, VNPay; kiểm thử tự động; Docker, CI/CD; báo cáo. Có dùng AI (Claude Code), khai báo ở thư mục docs/ai trong kho mã."),
    ("Trương Thế Tài\n2410060393", "Lập trình viên (DEV)", "Thiết kế lại giao diện nền tối, biểu đồ doanh thu, trang Tổng quan (KAN-46)."),
    ("Trần Vũ Luân\n2410060399", "Phân tích nghiệp vụ (BA)", "Khảo sát yêu cầu, làm tài liệu."),
], [3.8, 4.2, 7.7])
doc.add_paragraph("MỤC LỤC", style="TieuDeKhongSo")
them_truong(doc.add_paragraph(), 'TOC \\o "1-3" \\h \\z \\u', "Mục lục")
doc.add_paragraph("DANH MỤC HÌNH", style="TieuDeKhongSo")
them_truong(doc.add_paragraph(), 'TOC \\h \\z \\t "ChuThichHinh,1"', "Danh mục hình")
doc.add_paragraph("DANH MỤC BẢNG", style="TieuDeKhongSo")
them_truong(doc.add_paragraph(), 'TOC \\h \\z \\t "ChuThichBang,1"', "Danh mục bảng")
doc.add_paragraph("DANH MỤC TỪ VIẾT TẮT", style="TieuDeKhongSo")
BANG("Bảng 0.2. Các từ viết tắt", ["Viết tắt", "Ý nghĩa"], [
    ("API", "Giao diện lập trình ứng dụng"), ("CI/CD", "Tích hợp liên tục / phát hành liên tục"), ("CSDL", "Cơ sở dữ liệu"),
    ("CT, QĐ", "Mã công thức tính, mã quy định ràng buộc"), ("DFD", "Data Flow Diagram – sơ đồ luồng dữ liệu"), ("ERD", "Entity Relationship Diagram – sơ đồ thực thể liên kết"),
    ("HĐ", "Hóa đơn"), ("IPN", "Thông báo kết quả thanh toán VNPay gửi về máy chủ"), ("MH, XL", "Mã màn hình, mã xử lý"),
    ("NFR", "Non-functional Requirement – yêu cầu phi chức năng"), ("p95", "Mức thời gian mà 95% yêu cầu không vượt quá"), ("PR", "Pull Request – yêu cầu gộp mã nguồn"),
    ("REQ", "Mã yêu cầu chức năng"), ("SL", "Số lượng"), ("TC", "Test case – ca kiểm thử"), ("VAT", "Thuế giá trị gia tăng")], [3, 12.5])

doc.add_section(WD_SECTION.NEW_PAGE)
# ================= CHUONG 1 =================
h = H1("CHƯƠNG 1. HIỆN TRẠNG VÀ YÊU CẦU"); h.paragraph_format.page_break_before = False
H2("1.1. Hiện trạng")
H3("1.1.1. Thế giới thực liên quan")
P("Đề tài phục vụ một nhà hàng vừa và nhỏ, một chi nhánh, khách ăn tại chỗ, khoảng 10–20 bàn chia theo khu vực. Nhóm mô tả theo một nhà hàng giả định có 12 bàn ở ba khu vực: Tầng trệt, Sân vườn và Phòng VIP. Mọi số liệu trong báo cáo là dữ liệu giả lập.")
BANG("Bảng 1.1. Những người tham gia", ["Người tham gia", "Công việc", "Nhu cầu chính"], [
    ("Khách", "Gọi món, ăn, trả tiền", "Món ra đúng, tính tiền đúng và nhanh"),
    ("Phục vụ", "Xếp bàn, ghi món, chuyển phiếu cho bếp", "Biết bàn nào trống, không phải chạy vào bếp hỏi món"),
    ("Bếp", "Nhận phiếu, chế biến, báo món xong", "Biết món nào gọi trước, đọc rõ ghi chú"),
    ("Thu ngân", "Cộng tiền, thu tiền, đưa hóa đơn", "Không cộng nhầm, không thu thiếu món"),
    ("Quản lý", "Quản lý bàn, thực đơn, nhân viên; xem doanh thu", "Có số liệu trong ngày, không phải cộng sổ")], [2.8, 6, 6.7])
H3("1.1.2. Quy trình công việc")
P("Khi chưa có phần mềm, nhà hàng làm việc bằng giấy theo sáu bước dưới đây.")
BANG("Bảng 1.2. Quy trình phục vụ bằng giấy", ["Bước", "Người làm", "Việc đang làm", "Chỗ mất thời gian hoặc hay sai"], [
    ("1", "Phục vụ", "Nhìn quanh tìm bàn trống, mời khách ngồi", "Khu vực xa quầy phải đi tới nơi mới biết"),
    ("2", "Phục vụ", "Ghi món vào phiếu hai liên (MB1)", "Chữ khó đọc, thiếu ghi chú, ghi món đã hết"),
    ("3", "Phục vụ", "Mang một liên vào bếp, một liên ra quầy", "Thất lạc phiếu, hai liên không khớp khi gọi thêm"),
    ("4", "Bếp", "Xếp phiếu và nấu theo thứ tự", "Phiếu lẫn nhau, món gọi trước ra sau"),
    ("5", "Thu ngân", "Gom phiếu, tra giá, cộng tiền, viết hóa đơn (MB2)", "Tra sai giá, sót món, tính nhầm giảm giá và VAT"),
    ("6", "Quản lý", "Cộng hóa đơn vào sổ doanh thu cuối ngày (MB3)", "Chỉ có số liệu sau giờ đóng cửa, khó biết món bán chạy")], [1.2, 2.1, 6, 6.2])
H3("1.1.3. Mẫu biểu")
P("Ba mẫu biểu giấy được dùng trong quy trình trên. Hình 1.1 là bản nhóm vẽ lại để minh họa, không phải bản chụp của một nhà hàng cụ thể.")
HINH("mau_bieu.png", "Hình 1.1. Mẫu biểu giấy: phiếu gọi món, hóa đơn bán lẻ, sổ doanh thu ngày", 15.5)
H3("1.1.4. Quy định ràng buộc")
BANG("Bảng 1.3. Các quy định ràng buộc", ["Mã", "Loại", "Nội dung"], [
    ("QĐ1", "Ràng buộc", "Mỗi nhân viên có một tài khoản và một vai trò; chỉ dùng được chức năng của vai trò đó. Tài khoản bị khóa thì mất quyền ngay."),
    ("QĐ2", "Ràng buộc", "Mỗi bàn chỉ có tối đa một hóa đơn đang phục vụ. Không mở bàn đang có khách."),
    ("QĐ3", "Ràng buộc", "Chỉ hủy mở bàn khi chưa gọi món nào."),
    ("QĐ4", "Ràng buộc", "Chỉ gọi món đang bán, mỗi lần từ 1 đến 50 phần. Giá món được chốt lúc gọi."),
    ("QĐ5", "Ràng buộc", "Chỉ xóa món khi bếp chưa bắt đầu làm."),
    ("QĐ6", "Ràng buộc", "Trạng thái món chỉ đi một chiều: Chờ làm, Đang làm, Đã xong."),
    ("QĐ7", "Ràng buộc", "Giảm giá là số nguyên từ 0% đến 50%."),
    ("QĐ8", "Ràng buộc", "Chỉ thanh toán khi hóa đơn có món và bếp đã làm xong tất cả. Thanh toán xong bàn trở về trống."),
    ("QĐ9", "Ràng buộc", "Không xóa bàn đang có khách, không xóa khu vực còn bàn. Tên khu vực, tên bàn trong khu vực và tên món không trùng."),
    ("QĐ10", "Ràng buộc", "Món đã từng được gọi thì chỉ ngừng bán, không xóa hẳn."),
    ("QĐ11", "Ràng buộc", "Quản lý không tự khóa và không tự đổi vai trò của chính mình."),
    ("QĐ12", "Ràng buộc", "Kết quả VNPay chỉ được ghi nhận khi đúng chữ ký, đúng số tiền và chưa ghi nhận trước đó.")], [1.4, 2.3, 11.8])
H3("1.1.5. Quy định công thức tính")
BANG("Bảng 1.4. Các công thức tính", ["Mã", "Loại", "Nội dung"], [
    ("CT1", "Công thức tính", "Thành tiền của món = số lượng × đơn giá lúc gọi"),
    ("CT2", "Công thức tính", "Tạm tính = tổng thành tiền các món trong hóa đơn"),
    ("CT3", "Công thức tính", "Tiền giảm = tạm tính × % giảm giá / 100, làm tròn đến đồng"),
    ("CT4", "Công thức tính", "Tiền VAT = (tạm tính − tiền giảm) × 8 / 100, làm tròn đến đồng"),
    ("CT5", "Công thức tính", "Tổng cộng = tạm tính − tiền giảm + tiền VAT"),
    ("CT6", "Công thức tính", "Doanh thu ngày = tổng cộng của các hóa đơn đã thanh toán có giờ ra trong ngày"),
    ("CT7", "Công thức tính", "Trung bình mỗi hóa đơn = tổng doanh thu / số hóa đơn đã thanh toán")], [1.4, 2.9, 11.2])
P("Ví dụ: 2 phở bò giá 55.000 đ và 1 bò lúc lắc giá 120.000 đ, giảm 10%. Tạm tính 230.000 đ, tiền giảm 23.000 đ, VAT 16.560 đ, tổng cộng 223.560 đ. Ví dụ này được dùng lại ở các test case và ảnh minh họa phía sau.")

H2("1.2. Yêu cầu")
H3("1.2.1. Danh sách công việc được hỗ trợ trên máy tính")
BANG("Bảng 1.5. Danh sách yêu cầu chức năng", ["Stt", "Mã", "Công việc", "Người dùng", "Quy định liên quan", "Mức ưu tiên"], [
    ("1", "REQ-01", "Đăng nhập, đăng xuất, dùng chức năng theo vai trò", "Mọi nhân viên", "QĐ1", "Bắt buộc"),
    ("2", "REQ-02", "Xem sơ đồ bàn, mở bàn, hủy mở bàn", "Phục vụ, Thu ngân, Quản lý", "QĐ2, QĐ3", "Bắt buộc"),
    ("3", "REQ-03", "Gọi món kèm ghi chú, xóa món chưa làm", "Phục vụ, Thu ngân, Quản lý", "QĐ4, QĐ5, CT1, CT2", "Bắt buộc"),
    ("4", "REQ-04", "Xem món chờ và cập nhật trạng thái món", "Bếp, Quản lý", "QĐ6", "Bắt buộc"),
    ("5", "REQ-05", "Tính tiền, thanh toán tại quầy, in hóa đơn", "Thu ngân, Quản lý", "QĐ7, QĐ8, CT1–CT5", "Bắt buộc"),
    ("6", "REQ-06", "Báo cáo doanh thu theo ngày, món bán chạy", "Quản lý", "CT6, CT7", "Bắt buộc"),
    ("7", "REQ-07", "Quản lý khu vực và bàn", "Quản lý", "QĐ9", "Nên có"),
    ("8", "REQ-08", "Quản lý thực đơn", "Quản lý", "QĐ4, QĐ9, QĐ10", "Nên có"),
    ("9", "REQ-09", "Quản lý tài khoản nhân viên", "Quản lý", "QĐ1, QĐ11", "Nên có"),
    ("10", "REQ-10", "Thanh toán trực tuyến qua VNPay (môi trường thử)", "Thu ngân, Quản lý", "QĐ8, QĐ12, CT5", "Nên có"),
    ("11", "REQ-11", "Hỏi chatbot về giá món, bàn trống, bếp, doanh thu", "Mọi nhân viên", "QĐ1", "Có thể có")], [1, 1.9, 5.1, 2.9, 2.7, 1.9])
P("Ngoài phạm vi: đặt bàn trước, giao hàng, quản lý kho, chấm công, tích điểm và nhiều chi nhánh.")
H3("1.2.2. Yêu cầu phi chức năng")
BANG("Bảng 1.6. Yêu cầu phi chức năng", ["Mã", "Nhóm", "Yêu cầu đo được", "Cách đo"], [
    ("NFR-01", "Hiệu năng", "95% yêu cầu xem sơ đồ bàn và gọi món phản hồi trong 500 ms khi 10 người dùng đồng thời", "Script gọi API, mỗi người 40 vòng"),
    ("NFR-02", "Bảo mật", "Phiên hết hạn sau 8 giờ không dùng; khóa tài khoản thì 0 yêu cầu của phiên cũ được chấp nhận", "TC-NV-02, kiểm thử đơn vị"),
    ("NFR-03", "Toàn vẹn", "Sai lệch tiền 0 đồng so với CT1–CT5; một giao dịch VNPay ghi nhận đúng 1 lần dù thông báo gửi lặp", "Test khóa hành vi, kiểm thử VNPay"),
    ("NFR-04", "Kịp thời", "Món mới hiện ở màn hình bếp trong tối đa 5 giây, không phải tải lại trang", "Chu kỳ làm mới trong mã nguồn, thử trên giao diện"),
    ("NFR-05", "Triển khai", "Dựng cả hệ thống trên máy khác bằng 1 lệnh, trong tối đa 5 phút", "Công việc Docker trong pipeline"),
    ("NFR-06", "Bảo trì", "Test phát hiện ít nhất 90% đột biến trong phần tính tiền", "Công cụ PIT")], [2, 2, 7.3, 4.2])
H3("1.2.3. User story")
P("Backlog trên Jira (project KAN) có 6 epic. Các story chính được liệt kê ở Bảng 1.7.")
BANG("Bảng 1.7. Epic và các story", ["Epic", "Tên", "Story"], [
    ("KAN-4", "Xác thực và phân quyền", "KAN-11 Đăng nhập theo vai trò"),
    ("KAN-5", "Quản lý danh mục", "KAN-12 Danh sách món; KAN-13 Bàn và khu vực; KAN-18 Thực đơn; KAN-19 Nhân viên"),
    ("KAN-6", "Gọi món và bếp", "KAN-14 Sơ đồ bàn, gọi món; KAN-15 Màn hình bếp"),
    ("KAN-7", "Thanh toán và báo cáo", "KAN-16 Thanh toán; KAN-17 Báo cáo doanh thu"),
    ("KAN-20", "Chatbot và thanh toán trực tuyến", "KAN-21, KAN-24 Chatbot; KAN-22 VNPay"),
    ("KAN-28", "Triển khai, giao diện, tài liệu", "KAN-23 Codespaces; KAN-25 MySQL; KAN-26, KAN-46 Giao diện; KAN-27 README")], [2, 4.4, 9.1])
P("Năm story quan trọng nhất và tiêu chí chấp nhận:")
BANG("Bảng 1.8. Năm user story quan trọng nhất", ["Mã", "User story", "Tiêu chí chấp nhận"], [
    ("KAN-11\nREQ-01", "Là nhân viên, tôi muốn đăng nhập bằng tài khoản riêng để chỉ thấy việc của mình.", "1. Đúng tài khoản thì vào được, menu theo vai trò.\n2. Sai mật khẩu thì báo lỗi, không cấp phiên.\n3. Gọi chức năng khác vai trò thì bị từ chối (403)."),
    ("KAN-14\nREQ-02, 03", "Là phục vụ, tôi muốn mở bàn và gọi món trên sơ đồ bàn để không phải viết phiếu giấy.", "1. Bàn trống và bàn có khách khác màu.\n2. Bàn đang có khách không mở lại được.\n3. Món ngừng bán hoặc số lượng ngoài 1–50 bị từ chối.\n4. Tạm tính cập nhật ngay sau khi gọi."),
    ("KAN-15\nREQ-04", "Là bếp, tôi muốn thấy món theo thứ tự gọi để làm đúng thứ tự.", "1. Món gọi trước đứng trước, có tên bàn và ghi chú.\n2. Món mới hiện trong 5 giây.\n3. Không chuyển ngược trạng thái.\n4. Món chờ từ 15 phút được cảnh báo."),
    ("KAN-16\nREQ-05", "Là thu ngân, tôi muốn hệ thống tự tính tiền để không cộng nhầm.", "1. Tính đúng CT1–CT5.\n2. Giảm giá trên 50% bị từ chối.\n3. Bếp chưa xong thì không thanh toán được.\n4. Thanh toán xong bàn về trống, in được hóa đơn."),
    ("KAN-17\nREQ-06", "Là quản lý, tôi muốn xem doanh thu theo ngày để biết tình hình kinh doanh.", "1. Chọn được khoảng ngày, tối đa 366 ngày.\n2. Chỉ tính hóa đơn đã thanh toán.\n3. Ngày không bán vẫn hiện 0 đồng.\n4. Hiện 5 món bán chạy nhất.")], [2.1, 5.2, 8.2])

H2("1.3. Cách làm việc của nhóm")
H3("1.3.1. Mô hình vòng đời")
BANG("Bảng 1.9. So sánh thác nước và Scrum cho đề tài", ["Tiêu chí", "Thác nước", "Scrum", "Với đề tài này"], [
    ("Yêu cầu", "Chốt hết từ đầu", "Thay đổi được sau mỗi sprint", "Yêu cầu có đổi: chatbot và VNPay được bổ sung ở sprint 2, giao diện làm lại hai lần"),
    ("Sản phẩm chạy được", "Cuối dự án", "Sau mỗi sprint", "Cần thử sớm luồng gọi món – bếp – thanh toán"),
    ("Phát hiện lỗi", "Giai đoạn kiểm thử", "Trong từng story", "Lỗi tiền phải thấy sớm"),
    ("Tài liệu", "Đầy đủ theo giai đoạn", "Vừa đủ, viết dần", "Dễ bị dồn về cuối, thực tế nhóm đã gặp")], [2.8, 3.2, 3.6, 5.9])
P("Mô hình thác nước phù hợp khi yêu cầu ổn định và được hiểu rõ từ đầu [1]. Đề tài không thỏa điều kiện đó nên nhóm chọn Scrum [2]. Nhóm rút gọn cho quy mô nhỏ: giữ backlog, sprint, story point và bảng công việc; không họp hằng ngày.")
H3("1.3.2. Phân công và kế hoạch")
P("Vai trò và phần việc của từng người nằm ở Bảng 0.1 đầu báo cáo. Kế hoạch gồm ba sprint:")
BANG("Bảng 1.10. Kế hoạch các sprint", ["Sprint", "Thời gian", "Mục tiêu", "Kết quả"], [
    ("1", "19/11 – 09/12/2026", "Chức năng lõi: đăng nhập, bàn, gọi món, bếp, thanh toán, báo cáo", "12 việc, 55 điểm, hoàn thành"),
    ("2", "10/12 – 17/12/2026", "Quản lý danh mục, chatbot, VNPay, MySQL, Codespaces, giao diện", "12 việc, 47 điểm, hoàn thành"),
    ("3", "18/12 – 31/12/2026", "Kiểm thử, Docker, CI/CD, báo cáo, demo", "Đang thực hiện")], [1.4, 3.4, 7, 3.7])
P("Jira: https://fpt-team-ifw3lraj.atlassian.net (project KAN).")
P("GitHub: https://github.com/ThuanTOM/nhom10-quan-ly-nha-hang.")
HINH("12_jira_timeline.jpg", "Hình 1.2. Các epic và sprint trên Jira", 14)

# ================= CHUONG 2 =================
H1("CHƯƠNG 2. MÔ HÌNH HÓA YÊU CẦU")
H2("2.1. Mô hình luồng dữ liệu theo từng yêu cầu")
P("Mục này vẽ DFD cho sáu yêu cầu bắt buộc. Hình chữ nhật là tác nhân, hình tròn là tiến trình, hai gạch ngang là kho dữ liệu.")
def DFD(n, ma, ten, anh, dong, buoc, th):
    H3(f"2.1.{n}. {ma}: {ten}")
    HINH(anh, f"Hình 2.{n}. DFD của {ma} {ten}", 11.5)
    BANG(f"Bảng 2.{n}. Mô tả luồng dữ liệu của {ma}", ["Ký hiệu", "Từ", "Đến", "Dữ liệu"], dong, [1.7, 3.6, 3.6, 6.6])
    P(buoc, bold_head="Các bước xử lý: ", indent=False)
DFD(1, "REQ-01", "Đăng nhập", "dfd_req01.png", [("D1", "Nhân viên", "Đăng nhập", "Tên đăng nhập, mật khẩu"), ("D2", "NhanVien", "Đăng nhập", "Mật khẩu đã băm, vai trò, còn hoạt động"), ("D3", "Đăng nhập", "PhienDangNhap", "Mã phiên, vai trò, giờ hết hạn"), ("D4", "Đăng nhập", "Nhân viên", "Mã phiên và vai trò, hoặc lý do từ chối")],
    "(1) tìm tài khoản theo tên; (2) so khớp mật khẩu với bản băm; (3) kiểm tra tài khoản còn hoạt động; (4) tạo phiên và trả kết quả.", "")
DFD(2, "REQ-02", "Xem sơ đồ, mở bàn", "dfd_req02.png", [("D1", "Phục vụ", "Mở bàn", "Mã bàn"), ("D2", "Ban", "Mở bàn", "Tên bàn, khu vực, số ghế, trạng thái"), ("D3", "Mở bàn", "Ban", "Trạng thái Có khách (hoặc Trống khi hủy)"), ("D4", "HoaDon", "Mở bàn", "Hóa đơn đang phục vụ, tạm tính"), ("D5", "Mở bàn", "HoaDon", "Hóa đơn mới: bàn, người mở, giờ vào"), ("D6", "Mở bàn", "Phục vụ", "Sơ đồ bàn, hóa đơn mới hoặc lý do từ chối")],
    "(1) ghép bàn với hóa đơn đang phục vụ để hiện sơ đồ; (2) khi mở bàn, kiểm tra bàn trống theo QĐ2; (3) tạo hóa đơn; (4) đổi trạng thái bàn.", "")
DFD(3, "REQ-03", "Gọi món", "dfd_req03.png", [("D1", "Phục vụ", "Gọi món", "Mã hóa đơn, mã món, số lượng, ghi chú"), ("D2", "HoaDon", "Gọi món", "Trạng thái hóa đơn"), ("D3", "MonAn", "Gọi món", "Tên món, đơn giá, còn bán"), ("D4", "Gọi món", "ChiTietHoaDon", "Món, giá đã chốt, số lượng, trạng thái Chờ làm"), ("D5", "Gọi món", "Phục vụ", "Hóa đơn và tạm tính mới, hoặc lý do từ chối")],
    "(1) kiểm tra hóa đơn đang phục vụ; (2) kiểm tra số lượng và món còn bán theo QĐ4; (3) chép tên và giá vào chi tiết; (4) tính lại tạm tính theo CT1, CT2.", "")
DFD(4, "REQ-04", "Xử lý món tại bếp", "dfd_req04.png", [("D1", "Bếp", "Xử lý món", "Mã chi tiết, trạng thái mới"), ("D2", "HoaDon", "Xử lý món", "Hóa đơn đang phục vụ, tên bàn"), ("D3", "ChiTietHoaDon", "Xử lý món", "Món chưa xong, ghi chú, giờ gọi"), ("D4", "Xử lý món", "ChiTietHoaDon", "Trạng thái mới"), ("D5", "Xử lý món", "Bếp", "Danh sách món theo giờ gọi, hoặc lý do từ chối")],
    "(1) lấy món chưa xong của các hóa đơn đang phục vụ, xếp theo giờ gọi; (2) khi bếp bấm nút, kiểm tra chiều chuyển theo QĐ6; (3) ghi trạng thái mới.", "")
DFD(5, "REQ-05", "Thanh toán", "dfd_req05.png", [("D1", "Thu ngân", "Thanh toán", "Mã hóa đơn, % giảm giá, hình thức"), ("D2", "ChiTietHoaDon", "Thanh toán", "Số lượng, đơn giá, trạng thái bếp"), ("D3", "HoaDon", "Thanh toán", "Trạng thái hóa đơn"), ("D4", "Thanh toán", "HoaDon", "Các khoản tiền, hình thức, thu ngân, giờ ra"), ("D5", "Thanh toán", "Ban", "Trạng thái Trống"), ("D6", "Thanh toán", "Thu ngân", "Bảng tính, hóa đơn để in, hoặc lý do từ chối")],
    "(1) kiểm tra hóa đơn và bếp theo QĐ8; (2) kiểm tra giảm giá theo QĐ7; (3) tính tiền theo CT1–CT5; (4) ghi hóa đơn và trả bàn.", "")
DFD(6, "REQ-06", "Báo cáo doanh thu", "dfd_req06.png", [("D1", "Quản lý", "Báo cáo", "Từ ngày, đến ngày"), ("D2", "HoaDon", "Báo cáo", "Hóa đơn đã thanh toán: giờ ra, tổng tiền"), ("D3", "ChiTietHoaDon", "Báo cáo", "Tên món, số lượng, thành tiền"), ("D4", "Báo cáo", "Quản lý", "Tổng, số hóa đơn, trung bình, theo ngày, món bán chạy")],
    "(1) kiểm tra khoảng ngày; (2) lấy hóa đơn đã thanh toán; (3) cộng theo ngày bằng CT6, CT7; (4) gộp theo món, lấy 5 món có số lượng cao nhất.", "")
H2("2.2. Mô hình luồng dữ liệu chung cho toàn hệ thống")
HINH("dfd_muc0.png", "Hình 2.7. DFD mức 0", 11.5)
HINH("dfd_muc1.png", "Hình 2.8. DFD mức 1", 15.5)
P("Tên kho dữ liệu trùng với mục 2.1. Kho Ban được vẽ hai lần để tránh đường cắt nhau. Tiến trình 7 gộp REQ-07, REQ-08, REQ-09; tiến trình 8 là REQ-10. Chatbot (REQ-11) chỉ đọc các kho Ban, MonAn, HoaDon, ChiTietHoaDon và không ghi dữ liệu nên không vẽ để hình dễ đọc.")
H2("2.3. Mô hình UML")
H3("2.3.1. Biểu đồ use case")
HINH("sd_use_case.png", "Hình 2.9. Biểu đồ use case tổng quát", 14)
BANG("Bảng 2.7. Mô tả các use case chính", ["Use case", "Tác nhân", "Luồng chính", "Ngoại lệ"], [
    ("Đăng nhập", "Nhân viên", "Nhập tài khoản, hệ thống kiểm tra, hiện menu theo vai trò", "Sai mật khẩu; tài khoản bị khóa"),
    ("Mở bàn", "Phục vụ", "Chọn bàn trống, bấm Mở bàn, hệ thống tạo hóa đơn", "Bàn đang có khách"),
    ("Gọi món", "Phục vụ", "Chọn món, số lượng, ghi chú, bấm Gọi món; món chuyển xuống bếp", "Món ngừng bán; số lượng ngoài 1–50; hóa đơn đã đóng"),
    ("Cập nhật trạng thái món", "Bếp", "Xem món theo giờ gọi, bấm Bắt đầu làm, rồi Xong", "Chuyển ngược trạng thái; hóa đơn đã đóng"),
    ("Thanh toán hóa đơn", "Thu ngân", "Nhập giảm giá, chọn hình thức, xác nhận, in hóa đơn", "Bếp chưa xong; giảm giá trên 50%"),
    ("Báo cáo doanh thu", "Quản lý", "Chọn khoảng ngày, xem tổng, biểu đồ, món bán chạy", "Từ ngày sau đến ngày; quá 366 ngày")], [3, 2.1, 6.2, 4.2])
P("Quản lý cũng làm được việc của Phục vụ, Bếp và Thu ngân. Biểu đồ chỉ nối Quản lý với các use case riêng để giảm đường nối.")
H3("2.3.2. Biểu đồ hoạt động")
HINH("hd_goi_mon.png", "Hình 2.10. Biểu đồ hoạt động: mở bàn, gọi món và chế biến", 14.5)
HINH("hd_thanh_toan.png", "Hình 2.11. Biểu đồ hoạt động: thanh toán", 14.5)
H3("2.3.3. Biểu đồ tuần tự")
P("Kịch bản quan trọng nhất là một lượt phục vụ trọn vẹn, từ mở bàn đến thanh toán, vì đi qua bốn vai trò và hầu hết quy định.")
HINH("sd_tuan_tu.png", "Hình 2.12. Biểu đồ tuần tự: một lượt phục vụ", 14.5)
H3("2.3.4. Biểu đồ lớp mức phân tích")
HINH("sd_lop.png", "Hình 2.13. Biểu đồ lớp mức phân tích", 15)
P("Hóa đơn là lớp trung tâm, đại diện cho một lượt phục vụ. Chi tiết hóa đơn là thành phần của hóa đơn: hóa đơn mất thì chi tiết mất theo.")
H2("2.4. Bảng truy vết")
BANG("Bảng 2.8. Truy vết yêu cầu", ["Yêu cầu", "DFD", "Use case", "Tác nhân"], [
    ("REQ-01", "Hình 2.1", "Đăng nhập / Đăng xuất", "Nhân viên"), ("REQ-02", "Hình 2.2", "Xem sơ đồ bàn; Mở bàn; Hủy bàn", "Phục vụ"),
    ("REQ-03", "Hình 2.3", "Gọi món, ghi chú; Xóa món chưa làm", "Phục vụ"), ("REQ-04", "Hình 2.4", "Xem món chờ, cập nhật trạng thái món", "Bếp"),
    ("REQ-05", "Hình 2.5", "Thanh toán hóa đơn; In hóa đơn", "Thu ngân"), ("REQ-06", "Hình 2.6", "Báo cáo doanh thu, món bán chạy", "Quản lý"),
    ("REQ-07", "Hình 2.8, tiến trình 7", "Quản lý khu vực, bàn", "Quản lý"), ("REQ-08", "Hình 2.8, tiến trình 7", "Quản lý thực đơn", "Quản lý"),
    ("REQ-09", "Hình 2.8, tiến trình 7", "Quản lý nhân viên, vai trò", "Quản lý"), ("REQ-10", "Hình 2.8, tiến trình 8", "Thanh toán qua VNPay", "Thu ngân, VNPay"),
    ("REQ-11", "Mục 2.2 (chỉ đọc)", "Hỏi chatbot hỗ trợ", "Nhân viên")], [2, 4.2, 6.3, 3])
# ================= CHUONG 3 =================
H1("CHƯƠNG 3. THIẾT KẾ PHẦN MỀM")
H2("3.1. Thiết kế kiến trúc")
H3("3.1.1. Sơ đồ kiến trúc")
P("Hình 3.1 vẽ theo mô hình C4 mức container [3]. Hệ thống có ba container và một hệ thống ngoài.")
HINH("sd_c4.png", "Hình 3.1. Sơ đồ C4 mức container", 13)
BANG("Bảng 3.1. Vai trò từng phần", ["Thành phần", "Vai trò"], [
    ("Ứng dụng web (React)", "Hiện màn hình theo vai trò, kiểm tra dữ liệu nhập cơ bản, gọi API. Không chứa quy tắc tính tiền."),
    ("Máy chủ API (Spring Boot [4])", "Chia ba tầng. Controller nhận yêu cầu; Service giữ quy tắc nghiệp vụ; Repository truy cập dữ liệu. AuthInterceptor kiểm tra phiên và vai trò trước khi vào Controller."),
    ("Cơ sở dữ liệu", "Lưu 7 bảng. MySQL khi dùng thật, H2 trong bộ nhớ khi chạy thử và kiểm thử."),
    ("VNPay sandbox", "Nhận tiền thử, gửi kết quả có chữ ký về máy chủ API.")], [4.3, 11.2])
H3("3.1.2. Thuộc tính chất lượng")
BANG("Bảng 3.2. Ba kịch bản chất lượng", ["Phần", "Hiệu năng (NFR-01)", "Bảo mật (NFR-02)", "Toàn vẹn (NFR-03)"], [
    ("Nguồn", "10 nhân viên dùng cùng lúc", "Nhân viên vừa bị khóa tài khoản", "VNPay gửi lặp thông báo"),
    ("Kích thích", "Xem sơ đồ bàn, gọi món liên tục", "Dùng tiếp phiên đang mở", "Gửi hai lần cùng một kết quả"),
    ("Môi trường", "Giờ đông khách", "Đang làm việc", "Sau khi khách đã trả tiền"),
    ("Phản hồi", "Máy chủ trả dữ liệu, không lỗi", "Máy chủ hủy phiên và trả 401", "Lần đầu ghi nhận, lần sau trả mã 02"),
    ("Số đo", "p95 ≤ 500 ms", "0 yêu cầu được chấp nhận", "Hóa đơn ghi nhận đúng 1 lần"),
    ("Kết quả đo", "p95 27 ms, 800 yêu cầu, 0 lỗi", "Yêu cầu kế tiếp nhận 401", "Đạt, VnPayServiceTest")], [2.2, 4.4, 4.4, 4.5])
P("NFR-01 được đo ngày 24/12/2026 trên máy phát triển với H2, cả máy chủ và script gọi cùng một máy. Số đo chưa gồm độ trễ mạng và chưa đại diện cho MySQL trên máy chủ thật.")
H3("3.1.3. Quyết định kiến trúc")
BANG("Bảng 3.3. Các quyết định kiến trúc", ["Vấn đề", "Chọn", "Đã loại", "Lý do"], [
    ("Cách chia hệ thống", "Một máy chủ, chia tầng", "Microservice", "Quy mô một nhà hàng; gọi món và thanh toán cần chung một giao dịch CSDL"),
    ("Cập nhật màn hình bếp", "Hỏi lại mỗi 5 giây", "WebSocket", "Đạt NFR-04 với ít mã hơn; đổi lại máy chủ nhận thêm yêu cầu khi không có món mới"),
    ("Giữ phiên đăng nhập", "Mã phiên trong bộ nhớ máy chủ", "JWT", "Khóa tài khoản là hủy được phiên ngay (NFR-02); đổi lại khởi động lại máy chủ thì phải đăng nhập lại"),
    ("Giá món trên hóa đơn", "Chép giá vào chi tiết lúc gọi", "Tra giá hiện tại trong MonAn", "Đổi giá không làm sai hóa đơn và báo cáo cũ (QĐ4)"),
    ("Chatbot", "Luật do nhóm viết", "Gọi mô hình AI trả phí", "Không tốn chi phí, không gửi dữ liệu ra ngoài; đổi lại chỉ hiểu các mẫu câu đã biết")], [3, 3.4, 3, 6.1])

H2("3.2. Thiết kế dữ liệu")
H3("3.2.1. Sơ đồ luận lý")
HINH("sd_erd.png", "Hình 3.2. Sơ đồ thực thể liên kết", 15)
P("Nhóm chọn MySQL 8 [5] vì dữ liệu có quan hệ rõ, việc thanh toán phải sửa hóa đơn và bàn trong cùng một giao dịch, và phần mềm miễn phí. SQLite bị loại vì chỉ cho một luồng ghi tại một thời điểm. MongoDB bị loại vì báo cáo cần nối nhiều bảng. Tên cột trong MySQL viết dạng gạch dưới, ví dụ maHD thành mahd hoặc ma_hd theo quy tắc của Hibernate; báo cáo dùng tên thuộc tính trong mã nguồn.".replace("viết dạng gạch dưới, ví dụ maHD thành mahd hoặc ma_hd theo quy tắc của Hibernate; báo cáo dùng", "do Hibernate chuyển từ tên thuộc tính sang chữ thường có gạch dưới; báo cáo dùng"))
H3("3.2.2. Danh sách các thành phần của sơ đồ")
BANG("Bảng 3.4. Các thành phần của ERD", ["Stt", "Tên", "Loại", "Ý nghĩa", "Ghi chú"], [
    ("1", "KhuVuc", "Thực thể", "Khu vực trong nhà hàng", "Một khu vực có nhiều bàn"),
    ("2", "Ban", "Thực thể", "Bàn ăn", "Nối với KhuVuc"),
    ("3", "MonAn", "Thực thể", "Món trong thực đơn", "Có cờ còn bán"),
    ("4", "NhanVien", "Thực thể", "Tài khoản nhân viên", "HoaDon lưu họ tên người mở và thu ngân, không có khóa ngoại"),
    ("5", "HoaDon", "Thực thể", "Một lượt phục vụ tại một bàn", "Nối với Ban"),
    ("6", "ChiTietHoaDon", "Thực thể", "Một lần gọi một món", "Nối HoaDon với MonAn"),
    ("7", "GiaoDichVnPay", "Thực thể", "Một lần tạo thanh toán VNPay", "Giữ mã hóa đơn để đối soát, không ràng buộc khóa ngoại"),
    ("8", "KhuVuc – Ban", "Quan hệ 1–n", "Khu vực chứa bàn", "Bắt buộc phía Ban"),
    ("9", "Ban – HoaDon", "Quan hệ 1–n", "Bàn có nhiều lượt phục vụ", "Tối đa một hóa đơn đang phục vụ (QĐ2)"),
    ("10", "HoaDon – ChiTietHoaDon", "Quan hệ 1–n", "Hóa đơn gồm các món", "Xóa hóa đơn thì xóa chi tiết"),
    ("11", "MonAn – ChiTietHoaDon", "Quan hệ 1–n", "Món được gọi nhiều lần", "Lý do của QĐ10")], [1, 3.5, 2.7, 3.9, 4.4])
P("Phiên đăng nhập (PhienDangNhap) nằm trong bộ nhớ máy chủ nên không có trong ERD.")
H3("3.2.3. Danh sách thuộc tính của từng thành phần")
P("Hai bảng quan trọng nhất được mô tả ở đây. Năm bảng còn lại nằm ở Phụ lục A.")
TT = ["Stt", "Tên", "Loại", "Kiểu", "Miền giá trị", "Ý nghĩa"]; RT = [0.9, 3.1, 2.1, 2.5, 3.6, 3.3]
BANG("Bảng 3.5. Thuộc tính của HoaDon", TT, [
    ("1", "maHD", "Khóa chính", "Số nguyên", "Lớn hơn 0, tự tăng", "Định danh hóa đơn"), ("2", "ban", "Khóa ngoại", "Số nguyên", "Có trong Ban", "Bàn được phục vụ"),
    ("3", "nhanVienMo", "Thường", "Chuỗi (100)", "Họ tên nhân viên", "Người mở bàn"), ("4", "gioVao, gioRa", "Thường", "Ngày giờ", "gioRa trống khi chưa đóng", "Lúc mở và lúc thanh toán"),
    ("5", "trangThai", "Thường", "Liệt kê", "DANG_PHUC_VU, DA_THANH_TOAN, DA_HUY", "Tình trạng hóa đơn"), ("6", "giamGiaPhanTram", "Thường", "Số nguyên", "0 đến 50", "% giảm giá"),
    ("7", "tamTinh, tienGiam, tienVat, tongTien", "Thường", "Thập phân", "Từ 0, tính bằng đồng", "Kết quả CT2–CT5, có khi đã thanh toán"),
    ("8", "hinhThucThanhToan", "Thường", "Chuỗi (20)", "TIEN_MAT, CHUYEN_KHOAN, THE, VNPAY", "Cách trả tiền"), ("9", "thuNgan", "Thường", "Chuỗi (100)", "Họ tên nhân viên", "Người thu tiền")], RT)
BANG("Bảng 3.6. Thuộc tính của ChiTietHoaDon", TT, [
    ("1", "id", "Khóa chính", "Số nguyên", "Lớn hơn 0, tự tăng", "Định danh lần gọi"), ("2", "hoaDon", "Khóa ngoại", "Số nguyên", "Có trong HoaDon", "Hóa đơn chứa món"),
    ("3", "monAn", "Khóa ngoại", "Số nguyên", "Có trong MonAn", "Món được gọi"), ("4", "tenMon", "Thường", "Chuỗi (100)", "Không trống", "Tên món lúc gọi"),
    ("5", "donGia", "Thường", "Thập phân", "Lớn hơn 0", "Giá chốt lúc gọi (QĐ4)"), ("6", "soLuong", "Thường", "Số nguyên", "1 đến 50", "Số phần"),
    ("7", "ghiChu", "Thường", "Chuỗi (200)", "Có thể trống", "Yêu cầu của khách"), ("8", "trangThaiBep", "Thường", "Liệt kê", "CHO_LAM, DANG_LAM, DA_XONG", "Tình trạng món (QĐ6)"),
    ("9", "thoiGianGoi", "Thường", "Ngày giờ", "Lúc gọi món", "Xếp thứ tự ở bếp")], RT)

H2("3.3. Thiết kế giao diện")
H3("3.3.1. Sơ đồ liên kết và danh sách màn hình")
HINH("sd_man_hinh.png", "Hình 3.3. Sơ đồ liên kết màn hình", 14)
BANG("Bảng 3.7. Danh sách màn hình", ["Stt", "Mã số", "Loại", "Ý nghĩa", "Ghi chú"], [
    ("1", "MH-01", "Nhập liệu", "Đăng nhập", "Mọi nhân viên"), ("2", "MH-02", "Màn hình chính", "Tổng quan 7 ngày", "Quản lý"),
    ("3", "MH-03", "Màn hình chính", "Sơ đồ bàn", "Phục vụ, Thu ngân, Quản lý"), ("4", "MH-04", "Nhập liệu", "Gọi món", "Khung bên phải MH-03"),
    ("5", "MH-05", "Xử lý", "Bếp", "Bếp, Quản lý"), ("6", "MH-06", "Nhập liệu", "Thanh toán", "Hộp thoại; Thu ngân, Quản lý"),
    ("7", "MH-07", "Thông báo", "Kết quả VNPay", "Trang VNPay chuyển về"), ("8", "MH-08", "Tra cứu", "Báo cáo doanh thu", "Quản lý"),
    ("9", "MH-09", "Nhập liệu", "Quản lý khu vực, bàn", "Quản lý"), ("10", "MH-10", "Nhập liệu", "Quản lý thực đơn", "Quản lý"),
    ("11", "MH-11", "Nhập liệu", "Quản lý nhân viên", "Quản lý"), ("12", "MH-12", "Tra cứu", "Chatbot", "Nút nổi, có ở mọi trang"),
    ("13", "MH-13", "Thông báo", "Thông báo nhanh", "Có ở mọi trang")], [1, 1.9, 2.9, 4.5, 5.2])
H3("3.3.2. Mô tả chi tiết từng màn hình")
P("Mục này trình bày năm màn hình đại diện cho bốn loại: chính, nhập liệu, tra cứu và thông báo.")
TP = ["Stt", "Mã số", "Loại", "Ý nghĩa", "Ghi chú"]; RP = [1, 2.9, 2.5, 4.3, 4.8]; TB = ["Stt", "Biến cố", "Ý nghĩa", "Xử lý tương ứng", "Mã số xử lý"]; RB = [1, 3.6, 3.7, 4.9, 2.3]
P("a) MH-03 Sơ đồ bàn (màn hình chính)", indent=False)
HINH("wf_so_do.png", "Hình 3.4. Wireframe MH-03 Sơ đồ bàn", 11.5)
BANG("Bảng 3.8. Thành phần của MH-03", TP, [("1", "btnBan", "Nút dạng thẻ", "Một bàn trên sơ đồ", "Bàn có khách tô màu, hiện tạm tính và số món chờ"), ("2", "lblKhuVuc", "Nhãn", "Tên khu vực", "Nhóm các bàn"), ("3", "pnlChiTiet", "Khung", "Chi tiết bàn đang chọn", "Có hóa đơn thì hiện MH-04"), ("4", "btnMoBan", "Nút bấm", "Mở bàn đang chọn", "Chỉ hiện khi bàn trống")], RP)
BANG("Bảng 3.9. Biến cố của MH-03", TB, [("1", "Mở màn hình, mỗi 10 giây", "Cập nhật sơ đồ", "Tải lại danh sách bàn", "Chỉ đọc"), ("2", "Bấm một bàn", "Xem bàn đó", "Tải hóa đơn nếu có khách", "Chỉ đọc"), ("3", "Bấm Mở bàn", "Bắt đầu phục vụ", "Kiểm tra bàn trống, tạo hóa đơn", "XL-02")], RB)
P("b) MH-04 Gọi món (nhập liệu)", indent=False)
HINH("wf_goi_mon.png", "Hình 3.5. Wireframe MH-04 Gọi món", 11.5)
BANG("Bảng 3.10. Thành phần của MH-04", TP, [("1", "cboMon", "Danh sách chọn", "Chọn món, có kèm giá", "Chỉ có món đang bán"), ("2", "numSoLuong", "Ô tăng giảm", "Số phần", "1 đến 50"), ("3", "txtGhiChu", "Ô nhập", "Yêu cầu của khách", "Tối đa 200 ký tự"), ("4", "btnGoiMon", "Nút bấm", "Gửi món xuống bếp", "Khóa trong lúc gửi"), ("5", "tblMon", "Bảng", "Món đã gọi và trạng thái bếp", "Có dòng tạm tính"), ("6", "btnXoa", "Nút bấm", "Xóa món", "Chỉ hiện khi món Chờ làm"), ("7", "btnHuyBan", "Nút bấm", "Hủy mở bàn", "Chỉ hiện khi chưa có món"), ("8", "btnThanhToan", "Nút bấm", "Mở MH-06", "Chỉ Thu ngân, Quản lý")], RP)
BANG("Bảng 3.11. Biến cố của MH-04", TB, [("1", "Bấm Gọi món", "Thêm món vào hóa đơn", "Kiểm tra, chốt giá, lưu chi tiết", "XL-03"), ("2", "Bấm Xóa", "Bỏ món gọi nhầm", "Kiểm tra món Chờ làm rồi xóa (QĐ5)", "XL-03"), ("3", "Bấm Hủy mở bàn", "Khách đi khi chưa gọi", "Hỏi xác nhận, hủy hóa đơn, trả bàn (QĐ3)", "XL-02")], RB)
P("c) MH-06 Thanh toán (nhập liệu)", indent=False)
HINH("wf_thanh_toan.png", "Hình 3.6. Wireframe MH-06 Thanh toán", 11.5)
BANG("Bảng 3.12. Thành phần của MH-06", TP, [("1", "tblHoaDon", "Bảng", "Món, số lượng, đơn giá, thành tiền", "Chỉ xem"), ("2", "txtGiamGia", "Ô nhập số", "% giảm giá", "0 đến 50"), ("3", "cboHinhThuc", "Danh sách chọn", "Hình thức trả tiền", "VNPay mờ khi máy chủ chưa cấu hình"), ("4", "lblBangTinh", "Nhãn", "Tạm tính, giảm, VAT, tổng", "Tính lại khi đổi giảm giá"), ("5", "lblLoi", "Thông báo", "Lý do không thanh toán được", "Chỉ hiện khi có lỗi"), ("6", "btnXacNhan", "Nút bấm", "Xác nhận thanh toán", "Đổi thành Chuyển sang VNPay khi chọn VNPay"), ("7", "btnIn", "Nút bấm", "In hóa đơn", "Hiện sau khi thanh toán")], RP)
BANG("Bảng 3.13. Biến cố của MH-06", TB, [("1", "Đổi % giảm giá", "Xem trước tổng tiền", "Tính lại bảng tính", "XL-05"), ("2", "Bấm Xác nhận", "Thu tiền tại quầy", "Kiểm tra, tính, ghi nhận, trả bàn", "XL-05"), ("3", "Bấm Chuyển sang VNPay", "Trả trực tuyến", "Tạo giao dịch; khi có kết quả thì ghi nhận", "XL-06"), ("4", "Bấm In hóa đơn", "Đưa hóa đơn cho khách", "Mở hộp thoại in của trình duyệt", "Trên giao diện")], RB)
P("d) MH-08 Báo cáo doanh thu (tra cứu)", indent=False)
HINH("wf_bao_cao.png", "Hình 3.7. Wireframe MH-08 Báo cáo doanh thu", 11.5)
BANG("Bảng 3.14. Thành phần của MH-08", TP, [("1", "tabKhoang", "Nhóm nút", "7 ngày, 30 ngày, Tùy chọn", "Chọn nhanh"), ("2", "dtpTuNgay, dtpDenNgay", "Ô chọn ngày", "Khoảng cần xem", "Từ ngày không sau đến ngày"), ("3", "btnXem", "Nút bấm", "Xem báo cáo", "Khóa trong lúc tải"), ("4", "lblChiSo", "Nhãn", "Tổng, số hóa đơn, trung bình", "CT6, CT7"), ("5", "chtDoanhThu", "Biểu đồ đường", "Doanh thu theo ngày", "Ngày không bán hiện 0"), ("6", "tblNgay, tblMon", "Bảng", "Chi tiết ngày; món bán chạy", "Tối đa 5 món")], RP)
BANG("Bảng 3.15. Biến cố của MH-08", TB, [("1", "Chọn 7 hoặc 30 ngày", "Xem nhanh", "Đặt khoảng ngày và tải báo cáo", "XL-07"), ("2", "Bấm Xem báo cáo", "Xem khoảng tự chọn", "Kiểm tra khoảng ngày, tổng hợp", "XL-07")], RB)
P("e) MH-13 Thông báo", indent=False)
HINH("wf_thong_bao.png", "Hình 3.8. Wireframe MH-13 Thông báo", 11.5)
BANG("Bảng 3.16. Thành phần của MH-13", TP, [("1", "tstThanhCong", "Thông báo nổi", "Việc đã làm xong", "Tự ẩn"), ("2", "tstLoi", "Thông báo nổi", "Lý do bị từ chối", "Lấy nguyên câu máy chủ trả về"), ("3", "dlgXacNhan", "Hộp hỏi", "Hỏi trước khi hủy bàn", "OK hoặc Hủy")], RP)
BANG("Bảng 3.17. Biến cố của MH-13", TB, [("1", "Máy chủ trả kết quả", "Báo cho người dùng", "Hiện thông báo thành công hoặc lỗi", "Mọi XL"), ("2", "Bấm OK ở hộp hỏi", "Đồng ý hủy bàn", "Gửi yêu cầu hủy", "XL-02")], RB)

H2("3.4. Thiết kế xử lý")
H3("3.4.1. Danh sách các xử lý quan trọng")
BANG("Bảng 3.18. Danh sách xử lý", ["Stt", "Mã số", "Loại", "Ý nghĩa", "Ghi chú"], [
    ("1", "XL-01", "Kiểm tra", "Đăng nhập", "REQ-01, dùng QĐ1"), ("2", "XL-02", "Cập nhật", "Mở bàn, hủy mở bàn", "REQ-02, dùng QĐ2, QĐ3"),
    ("3", "XL-03", "Cập nhật", "Gọi món, xóa món", "REQ-03, dùng QĐ4, QĐ5, CT1, CT2"), ("4", "XL-04", "Cập nhật", "Đổi trạng thái món", "REQ-04, dùng QĐ6"),
    ("5", "XL-05", "Tính toán", "Tính tiền và ghi nhận thanh toán", "REQ-05, dùng QĐ7, QĐ8, CT1–CT5"), ("6", "XL-06", "Kiểm tra", "Nhận kết quả VNPay", "REQ-10, dùng QĐ12"),
    ("7", "XL-07", "Tổng hợp", "Báo cáo doanh thu", "REQ-06, dùng CT6, CT7")], [1, 1.9, 2.3, 4.8, 5.5])
H3("3.4.2. Mô tả chi tiết từng xử lý")
P("Số trong hình tròn là tiến trình con của DFD mức 1. Mã giả dùng lệnh TỪ CHỐI cho trường hợp dừng xử lý và trả thông báo.")
def XL(n, ten, anh, vao, ra, tien, hau, quytac, ngoaile):
    HINH(anh, f"Hình 3.{8+n}. DFD của XL-0{n} {ten}", 12.5)
    BANG(f"Bảng 3.{18+n}. Mô tả XL-0{n}", ["Mục", "Nội dung"], [(("1. Tên và mã",), f"{ten}, XL-0{n}"), (("2. Đầu vào",), vao), (("3. Đầu ra",), ra), (("4. Tiền điều kiện",), tien), (("5. Hậu điều kiện",), hau), (("6. Quy tắc nghiệp vụ",), quytac), (("7. Ngoại lệ và thông báo",), ngoaile)], [3.6, 11.9])
XL(1, "Đăng nhập", "xl01.png", "Tên đăng nhập, mật khẩu", "Mã phiên, họ tên, vai trò", "Tài khoản đã được Quản lý tạo", "Có phiên mới, hết hạn sau 8 giờ không dùng",
   "nv = tìm NhanVien theo tên\nNẾU không có nv HOẶC mật khẩu không khớp bản băm: TỪ CHỐI 401\nNẾU nv bị khóa: TỪ CHỐI 403\ntạo mã phiên ngẫu nhiên, lưu kèm vai trò và giờ hết hạn", "401 “Sai tên đăng nhập hoặc mật khẩu”\n403 “Tài khoản đã bị khóa”")
XL(2, "Mở bàn, hủy mở bàn", "xl02.png", "Mã bàn (mở) hoặc mã hóa đơn (hủy)", "Hóa đơn đang phục vụ, hoặc xác nhận đã hủy", "Đã đăng nhập vai trò Phục vụ, Thu ngân hoặc Quản lý", "Mở: bàn Có khách, có một hóa đơn mới. Hủy: hóa đơn Đã hủy, bàn Trống",
   "MỞ: NẾU bàn không trống: TỪ CHỐI 409\n    tạo hóa đơn (bàn, người mở, giờ vào); bàn = Có khách\nHỦY: NẾU hóa đơn đã có món: TỪ CHỐI 409\n    hóa đơn = Đã hủy; bàn = Trống", "409 “Bàn 1 đang có khách”\n409 “Bàn đã gọi món, không hủy được”")
XL(3, "Gọi món, xóa món", "xl03.png", "Mã hóa đơn, mã món, số lượng, ghi chú; hoặc mã chi tiết cần xóa", "Hóa đơn và tạm tính mới", "Hóa đơn đang phục vụ", "Có thêm chi tiết Chờ làm với giá đã chốt; hoặc bớt một chi tiết",
   "GỌI: NẾU số lượng < 1 HOẶC > 50: TỪ CHỐI 400\n    NẾU món ngừng bán: TỪ CHỐI 400\n    thêm chi tiết (tên, đơn giá hiện tại, số lượng, Chờ làm)\nXÓA: NẾU trạng thái món khác Chờ làm: TỪ CHỐI 409; ngược lại xóa\ntạm tính = tổng (số lượng × đơn giá)", "400 “Số lượng từ 1 đến 50”; 400 “Lẩu thái đã ngừng bán”\n409 “Phở bò bếp đã làm, không xóa được”; 409 “Hóa đơn đã đóng”")
XL(4, "Đổi trạng thái món", "xl04.png", "Mã chi tiết, trạng thái mới", "Món đã cập nhật", "Hóa đơn chứa món đang phục vụ", "Món mang trạng thái mới",
   "thứ tự: Chờ làm = 0, Đang làm = 1, Đã xong = 2\nNẾU hóa đơn đã đóng: TỪ CHỐI 409\nNẾU thứ tự mới ≤ thứ tự cũ: TỪ CHỐI 400\nghi trạng thái mới", "400 “Không thể chuyển Phở bò về trạng thái trước”\n409 “Hóa đơn đã đóng”")
XL(5, "Tính tiền, thanh toán", "xl05.png", "Mã hóa đơn, % giảm giá, hình thức, thu ngân", "Hóa đơn đã thanh toán để in", "Đã đăng nhập vai trò Thu ngân hoặc Quản lý", "Hóa đơn Đã thanh toán, đủ các khoản tiền và giờ ra; bàn Trống",
   "NẾU hình thức không thuộc danh sách: TỪ CHỐI 400\nNẾU hóa đơn đã đóng: TỪ CHỐI 409\nNẾU không có món: TỪ CHỐI 400\nNẾU còn món chưa xong: TỪ CHỐI 409\nNẾU giảm < 0 HOẶC giảm > 50: TỪ CHỐI 400\ntínhtiền theo CT2–CT5, ghi hóa đơn, bàn = Trống\n(toàn bộ nằm trong một giao dịch CSDL)".replace("tínhtiền", "tính tiền"), "400 “Giảm giá từ 0 đến 50%”; 400 “Hóa đơn chưa có món nào”\n409 “Còn 2 món bếp chưa làm xong, chưa thanh toán được”\n409 “Hóa đơn đã đóng”")
XL(6, "Nhận kết quả VNPay", "xl06.png", "Các tham số vnp_ và chữ ký", "Mã phản hồi theo đặc tả IPN của VNPay [6]", "Giao dịch đã được tạo khi thu ngân chọn VNPay", "Thành công: giao dịch Thành công, hóa đơn Đã thanh toán. Thất bại: hóa đơn giữ nguyên",
   "NẾU chữ ký HMAC-SHA512 sai: trả 97\nNẾU không có giao dịch: trả 01\nNẾU số tiền lệch: trả 04\nNẾU giao dịch đã ghi nhận: trả 02\nNẾU VNPay báo thất bại: giao dịch = Thất bại, trả 00\nNẾU hóa đơn đã đóng hoặc đã đổi: giao dịch = Thất bại, trả 00, báo Quản lý hoàn tiền\nngược lại ghi nhận như XL-05, trả 00", "97 “Chữ ký không hợp lệ, không ghi nhận kết quả.”\n04 “Số tiền không khớp với giao dịch.”\n02 “Giao dịch đã được ghi nhận trước đó.”")
XL(7, "Báo cáo doanh thu", "xl07.png", "Từ ngày, đến ngày", "Tổng, số hóa đơn, trung bình, doanh thu từng ngày, 5 món bán chạy", "Đã đăng nhập vai trò Quản lý", "Dữ liệu không đổi",
   "NẾU từ ngày > đến ngày: TỪ CHỐI 400\nNẾU dài quá 366 ngày: TỪ CHỐI 400\ntạo dòng 0 đồng cho mọi ngày trong khoảng\nVỚI MỖI hóa đơn đã thanh toán có giờ ra trong khoảng: cộng vào ngày, cộng số phần từng món\nxếp món theo số phần giảm dần, bằng nhau thì theo doanh thu, lấy 5", "400 “Từ ngày phải trước hoặc bằng đến ngày”\n400 “Chỉ xem tối đa 366 ngày”")
# ================= CHUONG 4 =================
KQ = json.load(open(os.path.join(GOC, "ket_qua_test.json"), encoding="utf-8")); TCJ = {x["ma"]: x for x in KQ["tc"]}; assert all(x["dat"] for x in KQ["tc"])
H1("CHƯƠNG 4. CÀI ĐẶT, THỬ NGHIỆM VÀ PHÁT HÀNH")
H2("4.1. Cài đặt")
H3("4.1.1. Môi trường và tổ chức mã nguồn")
BANG("Bảng 4.1. Môi trường phát triển", ["Phần", "Công nghệ, phiên bản"], [("Backend", "Java 21, Spring Boot 4.1, Spring Data JPA, Maven Wrapper"), ("Frontend", "React 18, Vite 4.5, Material UI 9, Node.js 20"), ("CSDL", "MySQL 8; H2 trong bộ nhớ khi chạy thử và kiểm thử"), ("Kiểm thử", "JUnit, Mockito, MockMvc, PIT"), ("Triển khai", "Docker Compose, nginx, GitHub Actions, GitHub Codespaces")], [3, 12.5])
CODE('''nhom10-quan-ly-nha-hang/
|-- .github/workflows/ci.yml   pipeline CI/CD
|-- backend/                   Dockerfile, pom.xml
|   |-- src/main/java/.../     auth, chatbot, controller, service, entity...
|   `-- src/test/java/.../     api, auth, chatbot, service
|-- frontend/                  Dockerfile, nginx.conf
|   `-- src/                   pages, components
|-- docs/                      ai, bao-cao, database
|-- scripts/kiem-tra-nhanh.sh  goi thu he thong sau khi dung
|-- docker-compose.yml, CHANGELOG.md, README.md''')
P("Quy ước mã: tên lớp, hàm, biến theo thuật ngữ nghiệp vụ tiếng Việt không dấu (HoaDon, moBan); quy tắc nghiệp vụ chỉ đặt ở Service; lỗi nghiệp vụ ném LoiNghiepVu kèm câu thông báo; tiền dùng BigDecimal. Frontend được kiểm bằng ESLint.").paragraph_format.space_before = Pt(6)
H3("4.1.2. Git, CI/CD và Docker")
P("Mỗi issue làm trên một nhánh feature/KAN-xx, mở pull request vào develop, sau đó phát hành từ develop sang main.")
HINH("sd_quy_trinh_git.png", "Hình 4.1. Quy trình đưa một thay đổi vào sản phẩm", 14)
P("Từ #37, mỗi pull request được pipeline kiểm tra tự động. Các pull request được gộp mà chưa có lượt duyệt (Approve) của thành viên khác trên GitHub; nhóm ghi nhận đây là khuyết điểm ở mục 5.2.")
BANG("Bảng 4.2. Các pull request hoàn thiện bản phát hành", ["PR", "Nội dung", "Người mở"], [
    ("#35", "Test API, test khóa hành vi, thử đột biến", "Thuần"), ("#36", "Docker Compose", "Thuần"),
    ("#37", "Pipeline CI/CD", "Thuần"), ("#38", "CHANGELOG, phiên bản, khai báo AI", "Thuần")], [2, 10, 3.5])
P("Pipeline chạy bằng GitHub Actions [7] trên mỗi pull request, gồm ba công việc: Backend và Frontend chạy song song, đạt cả hai thì chạy Docker. Công việc thứ tư chỉ chạy khi có thẻ phiên bản:")
B([("Backend: ", "kiểm thử đơn vị, kiểm thử API, thử đột biến."), ("Frontend: ", "kiểm tra mã bằng ESLint, build."), ("Docker: ", "dựng cả hệ thống bằng Docker Compose rồi gọi thử 5 bước."), ("Phát hành: ", "đưa ảnh Docker lên GitHub Container Registry, tạo bản phát hành.")])
P("Lần chạy đầu tiên trên pull request #37 đạt cả ba công việc trong 2 phút 26 giây: https://github.com/ThuanTOM/nhom10-quan-ly-nha-hang/actions/runs/51492193952")
P("Dựng sản phẩm trên máy khác bằng Docker [8], sau đó mở http://localhost:5173:")
CODE('''git clone https://github.com/ThuanTOM/nhom10-quan-ly-nha-hang.git
cd nhom10-quan-ly-nha-hang
docker compose up -d --build     # dung va chay
docker compose logs -f backend   # xem nhat ky
docker compose down              # dung, giu du lieu''')
H3("4.1.3. Tình trạng cài đặt các chức năng").paragraph_format.space_before = Pt(10)
BANG("Bảng 4.3. Tình trạng cài đặt", ["Stt", "Chức năng", "Mức độ hoàn thành", "Ý nghĩa"], [
    ("1", "REQ-01 Đăng nhập, phân quyền", "100%", "Mỗi vai trò chỉ dùng được việc của mình"), ("2", "REQ-02 Sơ đồ bàn, mở bàn", "100%", "Biết ngay bàn trống, không mở trùng"),
    ("3", "REQ-03 Gọi món", "100%", "Món xuống bếp không cần phiếu giấy"), ("4", "REQ-04 Màn hình bếp", "100%", "Làm đúng thứ tự gọi, có cảnh báo trễ"),
    ("5", "REQ-05 Thanh toán", "100%", "Tính tiền tự động, chặn khi bếp chưa xong"), ("6", "REQ-06 Báo cáo doanh thu", "100%", "Có số liệu ngay trong ngày"),
    ("7", "REQ-07 Quản lý khu vực, bàn", "100%", "Tự cập nhật sơ đồ bàn"), ("8", "REQ-08 Quản lý thực đơn", "100%", "Đổi giá không làm sai hóa đơn cũ"),
    ("9", "REQ-09 Quản lý nhân viên", "100%", "Khóa tài khoản có hiệu lực ngay"), ("10", "REQ-10 Thanh toán VNPay", "Đủ luồng trên sandbox", "Chưa có hợp đồng nên chưa nhận tiền thật, chưa có hoàn tiền"),
    ("11", "REQ-11 Chatbot", "100%", "Trả lời theo mẫu câu đã định nghĩa")], [1, 5, 3.4, 6.1])

H2("4.2. Thử nghiệm")
H3("4.2.1. Kế hoạch kiểm thử")
P("Phạm vi là 11 yêu cầu ở Bảng 1.5. Phần rủi ro cao được thử trước: tính tiền, VNPay, phân quyền, chuyển trạng thái.")
BANG("Bảng 4.4. Các mức kiểm thử", ["Mức", "Cách làm", "Số lượng", "Khi nào chạy"], [
    ("Đơn vị và tích hợp Service", "JUnit cho từng quy tắc, có dùng H2", "72 ca", "Mỗi pull request"),
    ("API tự động", "MockMvc gọi qua HTTP, có kiểm tra phiên và vai trò", "6 ca", "Mỗi pull request"),
    ("Hệ thống qua API", "Script gọi máy chủ đang chạy theo test case", f"{len(TCJ)} ca", "Trước khi phát hành"),
    ("Khói (smoke)", "Dựng bằng Docker, gọi thử 5 bước", "5 bước", "Mỗi pull request"),
    ("Giao diện", "Thao tác tay trên trình duyệt", "Các màn hình ở mục 4.2.5", "Trước khi phát hành")], [3.7, 5.6, 2.9, 3.3])
P("Lần chạy ngày 24/12/2026: 78/78 ca tự động đạt (72 đơn vị và tích hợp, 6 API). Chưa có kiểm thử giao diện tự động và kiểm thử tải.")
H3("4.2.2. Nội dung các bảng dữ liệu thử")
P("Dữ liệu do lớp DuLieuMau nạp khi CSDL trống, toàn bộ là giả lập.")
BANG("Bảng 4.5. Dữ liệu thử của MonAn", ["maMon", "tenMon", "donGia", "conBan"], [("1", "Phở bò", "55.000", "Có"), ("2", "Cơm chiên hải sản", "65.000", "Có"), ("3", "Gỏi cuốn tôm thịt", "45.000", "Có"), ("4", "Bò lúc lắc", "120.000", "Có"), ("5", "Trà đá", "5.000", "Có"), ("6", "Nước cam", "30.000", "Có"), ("7", "Lẩu thái", "250.000", "Không")], [2.2, 6, 3.5, 3])
BANG("Bảng 4.6. Dữ liệu thử của Ban (trích 6 trong 12 dòng)", ["maBan", "tenBan", "soGhe", "Khu vực", "trangThai"], [("1", "Bàn 1", "4", "Tầng trệt", "TRONG"), ("2", "Bàn 2", "4", "Tầng trệt", "TRONG"), ("7", "Bàn 7", "6", "Sân vườn", "TRONG"), ("8", "Bàn 8", "6", "Sân vườn", "TRONG"), ("11", "VIP 1", "10", "Phòng VIP", "TRONG"), ("12", "VIP 2", "12", "Phòng VIP", "TRONG")], [2, 3, 2, 4.5, 3.2])
BANG("Bảng 4.7. Dữ liệu thử của NhanVien (chỉ có 4 dòng)", ["maNV", "tenDangNhap", "hoTen", "vaiTro", "hoatDong"], [("1", "quanly", "Nguyễn Văn Quản", "QUAN_LY", "Có"), ("2", "thungan", "Trần Thị Thu", "THU_NGAN", "Có"), ("3", "phucvu", "Lê Văn Phục", "PHUC_VU", "Có"), ("4", "bep", "Phạm Văn Bếp", "BEP", "Có")], [1.8, 3.2, 4.5, 3.2, 2.2])
BANG("Bảng 4.8. Dữ liệu ChiTietHoaDon sinh ra khi chạy test case", ["Hóa đơn", "tenMon", "donGia", "soLuong", "ghiChu", "Thành tiền"], [("1", "Phở bò", "55.000", "2", "Ít hành", "110.000"), ("1", "Bò lúc lắc", "120.000", "1", "", "120.000"), ("1", "Trà đá (đã xóa ở TC-GM-05)", "5.000", "1", "", "5.000")], [1.8, 5, 2.2, 1.9, 2.2, 2.4])
H3("4.2.3. Các test case đã chạy")
# ma bao cao: (ma script, REQ, tien dieu kien, thao tac, mong doi, ket qua viet lai)
TC = {
 "TC-DN-01": ("AUTH-01", "REQ-01", "Tài khoản quanly hoạt động", "Đăng nhập đúng mật khẩu", "Vào được, có phiên", "200, nhận mã phiên"),
 "TC-DN-02": ("AUTH-02", "REQ-01", "Tài khoản quanly hoạt động", "Đăng nhập sai mật khẩu", "Từ chối", None), "TC-DN-03": ("AUTH-03", "REQ-01", "Chưa đăng nhập", "Gọi API sơ đồ bàn", "Từ chối", None),
 "TC-DN-04": ("AUTH-04", "REQ-01", "Đăng nhập phucvu", "Gọi API báo cáo", "Từ chối vì sai vai trò", None),
 "TC-BAN-01": ("BAN-01", "REQ-02", "Dữ liệu mẫu", "Xem sơ đồ bàn", "Hiện đủ 12 bàn", "200, 12 bàn"), "TC-BAN-02": ("BAN-02", "REQ-02", "Bàn 1 trống", "Mở Bàn 1", "Có hóa đơn đang phục vụ", "200, DANG_PHUC_VU"),
 "TC-BAN-03": ("BAN-03", "REQ-02", "Bàn 1 có khách", "Mở Bàn 1 lần nữa", "Từ chối", None), "TC-BAN-04": ("GM-04", "REQ-02", "Bàn 1 đã gọi món", "Hủy mở bàn", "Từ chối", None),
 "TC-GM-01": ("GM-01", "REQ-03", "Bàn 1 đã mở", "Gọi 2 phở bò, ghi chú “Ít hành”", "Tạm tính 110.000", "200, tạm tính 110.000"), "TC-GM-02": ("GM-02", "REQ-03", "Lẩu thái ngừng bán", "Gọi 1 lẩu thái", "Từ chối", None),
 "TC-GM-03": ("GM-03", "REQ-03", "Bàn 1 đã mở", "Gọi 51 phở bò", "Từ chối", None), "TC-GM-05": ("GM-05", "REQ-03", "Trà đá đang Chờ làm", "Xóa trà đá", "Tạm tính còn 230.000", "200, tạm tính 230.000"),
 "TC-GM-06": ("GM-06", "REQ-03", "Phở bò đang làm", "Xóa phở bò", "Từ chối", None),
 "TC-BEP-01": ("BEP-01", "REQ-04", "Gọi phở bò trước, bò lúc lắc sau", "Xem món chờ", "Phở bò đứng trước", "200, phở bò rồi bò lúc lắc"), "TC-BEP-02": ("BEP-02", "REQ-04", "Phở bò Chờ làm", "Bấm Bắt đầu làm", "Chuyển Đang làm", "200, DANG_LAM"),
 "TC-BEP-03": ("BEP-03", "REQ-04", "Phở bò Đang làm", "Chuyển về Chờ làm", "Từ chối", None),
 "TC-TT-01": ("TT-01", "REQ-05", "Còn 2 món chưa xong", "Thanh toán tiền mặt", "Từ chối", None), "TC-TT-02": ("TT-02", "REQ-05", "Tạm tính 230.000", "Giảm giá 10%", "Giảm 23.000, VAT 16.560, tổng 223.560", "200, đúng ba số"),
 "TC-TT-03": ("TT-03", "REQ-05", "Tạm tính 230.000", "Giảm giá 60%", "Từ chối", None), "TC-TT-04": ("TT-04", "REQ-05", "Đăng nhập phucvu", "Thanh toán", "Từ chối vì sai vai trò", None),
 "TC-TT-05": ("TT-05", "REQ-05", "Bếp đã xong hết", "Thanh toán tiền mặt, giảm 10%", "Tổng 223.560, bàn về trống", "200, tổng 223.560, bàn TRONG"), "TC-TT-06": ("TT-06", "REQ-05", "Hóa đơn đã thanh toán", "Thanh toán lần nữa", "Từ chối", None),
 "TC-BC-01": ("BC-01", "REQ-06", "Có 1 hóa đơn 223.560", "Xem báo cáo hôm nay", "1 hóa đơn, 223.560", "200, 1 hóa đơn, 223.560"), "TC-BC-02": ("BC-02", "REQ-06", "Đăng nhập quanly", "Từ ngày sau đến ngày", "Từ chối", None),
 "TC-DM-01": ("DM-01", "REQ-07", "Tầng trệt còn bàn", "Xóa Tầng trệt", "Từ chối", None), "TC-DM-02": ("DM-02", "REQ-08", "Đã có Phở bò", "Thêm món “phở BÒ”", "Từ chối vì trùng tên", None),
 "TC-NV-01": ("DM-03", "REQ-09", "Đăng nhập quanly", "Tự khóa tài khoản mình", "Từ chối", None), "TC-NV-02": ("DM-04", "REQ-09", "phucvu đang có phiên", "Khóa phucvu, dùng tiếp phiên cũ rồi đăng nhập lại", "Cả hai bị từ chối", "401 với phiên cũ; 403 “Tài khoản đã bị khóa”"),
 "TC-NV-03": ("NV-00", "REQ-09", "Đăng nhập quanly", "Xem danh sách nhân viên", "Không lộ mật khẩu băm", "200, không có trường mật khẩu"),
 "TC-VNP-01": ("VNP-01", "REQ-10", "Máy chủ chưa có khóa VNPay", "Chọn VNPay", "Từ chối, nêu lý do", "503 “Chưa cấu hình VNPay…”"), "TC-CB-01": ("CB-01", "REQ-11", "Đăng nhập thungan", "Hỏi “giá phở bò”", "Trả lời giá", "200, “Phở bò giá 55.000 đ, đang bán.”")}
assert sorted(v[0] for v in TC.values()) == sorted(TCJ)
def dong_tc(m): s, r, t, d, mm, k = TC[m]; j = TCJ[s]; return (m, r, t, d, mm, "Đạt. " + (k or f"{j['http']} “{j['ghi']}”"))
CHINH = ["TC-DN-02", "TC-DN-04", "TC-BAN-03", "TC-GM-01", "TC-GM-02", "TC-GM-06", "TC-BEP-01", "TC-BEP-03", "TC-TT-01", "TC-TT-02", "TC-TT-03", "TC-TT-05", "TC-BC-01", "TC-NV-02"]
COT = ["Mã", "Yêu cầu", "Tiền điều kiện", "Dữ liệu và thao tác", "Kết quả mong đợi", "Kết quả thực tế"]; RC = [2.35, 1.95, 2.6, 2.75, 2.55, 3.5]
P(f"Script gọi API của một máy chủ mới dựng, chạy ngày 24/12/2026, {len(TC)}/{len(TC)} ca đạt. Bảng 4.9 trích 14 ca; các ca còn lại ở Phụ lục B. Số ở cột cuối là mã HTTP và câu thông báo máy chủ trả về.")
BANG("Bảng 4.9. Các test case tiêu biểu", COT, [dong_tc(m) for m in CHINH], RC)
P("Các trường hợp VNPay sai chữ ký, sai số tiền và gửi lặp được kiểm bằng VnPayServiceTest (7 ca), chạy tự động trong pipeline.")
H3("4.2.4. Báo cáo lỗi")
BANG("Bảng 4.10. Các lỗi đã ghi nhận", ["Mã", "Mô tả, cách tái hiện", "Nguyên nhân", "Cách xử lý", "Tình trạng"], [
    ("KAN-43", "Màn hình gọi món: ô nhập Ghi chú dài quá khung, đẩy nút gọi món ra ngoài", "Hàng công cụ dùng flex nhưng ô nhập không co lại", "Cho ô nhập co theo khung trong App.css; đã xem ở 1440 px và 800 px", "Đã đóng"),
    ("KAN-44", "Chữ trên mọi nút bị viết hoa", "Mặc định của Material UI", "Đặt textTransform: none trong theme", "Đã đóng"),
    ("KAN-45", "Mở cổng 5173 trên Codespaces báo lỗi 502", "Nhiều khả năng do cổng được chuyển tiếp trước khi Vite chạy xong", "Dừng rồi thêm lại cổng 5173; ghi vào mục xử lý lỗi của README", "Đã đóng"),
    ("KAN-46", "Nút Xóa trong bảng gọi món bị che", "Bảng rộng hơn khung sau khi đổi giao diện", "Sửa CSS bảng gọi món, pull request #29", "Đã sửa"),
    ("Chưa tạo issue", "Thu tiền xong, để yên tối đa 10 giây: cửa sổ hóa đơn tự biến mất, chưa kịp in", "Sơ đồ bàn tự làm mới, bàn đã trống nên hóa đơn đang xem bị xóa", "Cửa sổ thanh toán giữ hóa đơn riêng tới khi được đóng (SoDoBan.jsx, bản 1.0.1)", "Đã sửa"),
    ("Chưa tạo issue", "Màn hình thấp: nút chatbot nổi che nút ở góc phải dưới", "Nút nổi có vị trí cố định", "Chưa sửa; tạm thời cuộn trang", "Còn mở")], [1.9, 4.6, 3.6, 3.7, 1.8])
H3("4.2.5. Màn hình và báo biểu")
P("Ảnh chụp ngày 23/12/2026 trên bản chạy thử, dữ liệu giả lập ở mục 4.2.2. Dưới mỗi ảnh là số liệu đã dùng.")
def CHUP(n, f, ten, so, r=12.5): HINH(f, f"Hình 4.{n}. {ten}", r); doc.paragraphs[-1].paragraph_format.keep_with_next = True; P(so, bold_head="Số liệu: ", indent=False)
CHUP(2, "01_dang_nhap.jpg", "MH-01 Đăng nhập", "tài khoản mẫu, chưa đăng nhập.", 11)
CHUP(3, "02_so_do_ban.jpg", "MH-03 Sơ đồ bàn", "12 bàn mẫu; Bàn 1, 5, 7 có khách, tạm tính 190.000 đ, 230.000 đ và 250.000 đ (CT2).")
CHUP(4, "03_goi_mon.jpg", "MH-04 Gọi món", "Bàn 1, hóa đơn #1: 2 phở bò (ghi chú “Ít cay”), 1 cơm chiên hải sản, 3 trà đá; tạm tính 190.000 đ. Nút Xóa cuối bảng bị nút chatbot che, là lỗi còn mở ở Bảng 4.10.")
CHUP(5, "04_bep.jpg", "MH-05 Bếp", "3 món của Bàn 1 đang chờ; 2 món của Bàn 7 đang làm. Món chờ từ 15 phút sẽ có nhãn Trễ.")
CHUP(6, "06_thanh_toan.jpg", "MH-06 Thanh toán", "Bàn 5, tạm tính 230.000 đ, giảm 0%, VAT 18.400 đ, tổng 248.400 đ.")
CHUP(7, "14_vnpay_sandbox.png", "MH-07 Kết quả VNPay", "hóa đơn #4 của Bàn 7, tạm tính 250.000 đ, VAT 20.000 đ, tổng 270.000 đ, trả bằng thẻ thử của VNPay.", 9)
CHUP(8, "05_bao_cao.jpg", "MH-08 Báo cáo doanh thu", "từ 17/12 đến 23/12/2026 có 1 hóa đơn đã thanh toán, doanh thu 277.020 đ.")
CHUP(9, "08_thuc_don.jpg", "MH-10 Quản lý thực đơn", "7 món ở Bảng 4.5.", 11)
P("Ảnh của Tổng quan, Quản lý bàn, Nhân viên và Chatbot nằm ở Phụ lục C.")

H2("4.3. Phát hành và bảo trì")
H3("4.3.1. Bản phát hành")
P("Phiên bản đánh số CHÍNH.PHỤ.VÁ theo Semantic Versioning [9]. Bản nộp mang số 1.0.1; khi phát hành, nhánh main được gắn thẻ v1.0.1. Nội dung thay đổi ghi trong CHANGELOG.md.")
BANG("Bảng 4.11. Danh sách thành phần cấu hình", ["Thành phần", "Vị trí", "Kiểm soát phiên bản"], [
    ("Mã nguồn", "backend/, frontend/", "Git, version 1.0.1 trong pom.xml và package.json"), ("Thư viện", "pom.xml, package-lock.json", "Khóa phiên bản trong tệp"),
    ("Môi trường chạy", "Dockerfile, docker-compose.yml, nginx.conf", "Git, ảnh nền ghi rõ phiên bản"), ("Pipeline", ".github/workflows/ci.yml", "Git"),
    ("CSDL", "docs/database/, lớp thực thể", "Git; bảng do Hibernate tạo"), ("Tài liệu", "README.md, CHANGELOG.md, docs/", "Git"),
    ("Khóa VNPay, mật khẩu CSDL thật", "Biến môi trường trên máy chạy", "Không đưa vào Git")], [4, 6, 5.5])
H3("4.3.2. Kế hoạch bảo trì")
P("Kế hoạch áp dụng nếu phần mềm được dùng tại một nhà hàng, giờ mở cửa 9:00–22:00.")
BANG("Bảng 4.12. Các loại bảo trì", ["Loại", "Việc cụ thể", "Chu kỳ"], [
    ("Sửa lỗi", "Tiếp nhận lỗi trên Jira, viết test tái hiện, sửa, phát hành bản VÁ", "Khi có lỗi"),
    ("Thích nghi", "Cập nhật Java, Spring Boot, thư viện frontend; theo dõi thay đổi thuế suất và đặc tả VNPay", "Mỗi quý, hoặc khi có quy định mới"),
    ("Hoàn thiện", "Thêm chức năng ở mục 5.3, phát hành bản PHỤ", "Theo sprint"),
    ("Phòng ngừa", "Sao lưu MySQL, thử khôi phục, xem nhật ký lỗi, chạy lại thử đột biến", "Sao lưu mỗi ngày; thử khôi phục mỗi tháng")], [2.5, 9, 4])
BANG("Bảng 4.13. Mức ưu tiên và thời hạn xử lý", ["Mức", "Ví dụ", "Phản hồi", "Xử lý xong"], [
    ("1 – Khẩn cấp", "Không gọi món hoặc không thanh toán được; tính sai tiền", "30 phút trong giờ mở cửa", "4 giờ"),
    ("2 – Cao", "VNPay không ghi nhận, báo cáo sai số", "2 giờ", "1 ngày"), ("3 – Trung bình", "Màn hình hiện sai, có cách làm khác", "1 ngày", "1 tuần"),
    ("4 – Thấp", "Lỗi trình bày, đề nghị cải tiến", "3 ngày", "Sprint kế tiếp")], [2.8, 6.4, 3.4, 2.9])
P("Khi có sự cố mức 1, nhà hàng ghi phiếu giấy theo mẫu MB1 để không gián đoạn phục vụ. Nếu bản mới gây lỗi, chạy lại ảnh Docker của phiên bản trước. Người chịu trách nhiệm: trưởng nhóm nhận và phân loại lỗi, lập trình viên sửa, một người khác duyệt pull request.")
H3("4.3.3. Phân tích tác động")
P("Thay đổi giả định: mỗi món có thuế suất riêng (ví dụ đồ ăn 8%, đồ uống có cồn 10%) thay cho một mức 8% chung.")
BANG("Bảng 4.14. Tác động của thay đổi thuế suất theo món", ["Mặt", "Ảnh hưởng", "Mức"], [
    ("Yêu cầu", "Sửa CT4: VAT tính theo từng món rồi cộng; cần quy định cách chia tiền giảm cho từng món; REQ-05, REQ-08 đổi", "Lớn"),
    ("Mã nguồn", "ThanhToanService.tinhTien nhận danh sách món thay vì một số tạm tính; MonAn, ChiTietHoaDon thêm thueSuat; VnPayService dùng lại nên phải kiểm theo", "Lớn"),
    ("Kiểm thử", "Sửa 15 test khóa hành vi, thêm ca hóa đơn trộn hai mức thuế; TC-TT-02, TC-TT-05 giữ nguyên vì chỉ có món 8%", "Vừa"),
    ("Dữ liệu", "Thêm cột thueSuat, gán 8 cho món và hóa đơn cũ; hóa đơn cũ giữ nguyên tiền đã ghi", "Vừa"),
    ("Tài liệu, giao diện", "MH-06 và hóa đơn in tách VAT theo mức; MH-10 thêm ô thuế suất; sửa README, CHANGELOG", "Vừa"),
    ("Vận hành", "Sao lưu trước khi nâng cấp, cập nhật ngoài giờ mở cửa, phát hành 1.1.0", "Nhỏ")], [2.8, 10.9, 1.8])
H3("4.3.4. Test khóa hành vi")
P("Tệp TinhTienKhoaHanhViTest.java ghi lại hành vi hiện tại của phần tính tiền bằng 15 ca: các mức giảm 0%, 10%, 50%, làm tròn, hóa đơn trống, bếp chưa xong, hình thức sai và trạng thái sau thanh toán. Ai sửa làm đổi kết quả thì test báo ngay.")
P("Thử đột biến bằng PIT [10] cố ý sửa sai mã nguồn rồi xem test có phát hiện không:")
BANG("Bảng 4.15. Kết quả thử đột biến trên ThanhToanService", ["Bộ test", "Đột biến bị phát hiện", "Tỷ lệ", "Dòng mã được chạy"], [("ThanhToanServiceTest (cũ)", "21/33", "64%", "39/43"), ("TinhTienKhoaHanhViTest (mới)", "33/33", "100%", "43/43")], [5.5, 4, 2.5, 3.5])
P("Bộ cũ chạy qua gần hết dòng mã nhưng bỏ lọt 12 đột biến. Như vậy tỷ lệ dòng được chạy cao chưa đủ để kết luận bộ test tốt. Pipeline đặt ngưỡng 90%, thấp hơn thì báo hỏng (NFR-06).")

# ================= CHUONG 5 =================
H1("CHƯƠNG 5. TỔNG KẾT")
H2("5.1. Các kết quả đã thực hiện")
BANG("Bảng 5.1. Đối chiếu với danh sách yêu cầu", ["Yêu cầu", "Kết quả", "Bằng chứng"], [
    ("REQ-01 đến REQ-06 (bắt buộc)", "Hoàn thành 6/6", "TC-DN, TC-BAN, TC-GM, TC-BEP, TC-TT, TC-BC"), ("REQ-07 đến REQ-09 (nên có)", "Hoàn thành 3/3", "TC-DM, TC-NV"),
    ("REQ-10 (nên có)", "Hoàn thành trên sandbox", "VnPayServiceTest, Hình 4.7"), ("REQ-11 (có thể có)", "Hoàn thành", "TC-CB-01, ChatbotServiceTest"),
    ("NFR-01", "Đạt: p95 27 ms", "Mục 3.1.2"), ("NFR-02, NFR-03", "Đạt", "TC-NV-02, VnPayServiceTest, TinhTienKhoaHanhViTest"),
    ("NFR-04", "Đạt: chu kỳ 5 giây", "ManHinhBep.jsx"), ("NFR-05", "Đạt: 1 lệnh, 1 phút 24 giây trên GitHub Actions", "Pipeline ở mục 4.1.2"), ("NFR-06", "Đạt: 100%", "Bảng 4.15")], [5, 5, 5.5])
H2("5.2. Đánh giá ưu, khuyết điểm")
P("Ưu điểm:", indent=False)
B(["Phủ trọn một lượt phục vụ từ mở bàn đến báo cáo, vì nhóm làm luồng chính trước rồi mới thêm chatbot và VNPay.",
   "Phần tính tiền đáng tin cậy, vì quy tắc nằm ở một lớp duy nhất và có test khóa hành vi.",
   "Dựng lại được trên máy khác bằng một lệnh, và pipeline kiểm tra điều này ở mỗi pull request."])
P("Khuyết điểm:", indent=False)
B(["Công việc phân bổ không đều: phần lớn mã nguồn do một thành viên làm. Nguyên nhân: nhóm không chia story nhỏ theo người từ sprint 1.",
   "Chưa có rà soát chéo trên GitHub, và CI đến cuối dự án mới có. Nguyên nhân: nhóm ưu tiên chức năng, xem quy trình là việc làm sau.",
   "Khởi động lại máy chủ thì mọi người phải đăng nhập lại. Nguyên nhân: phiên lưu trong bộ nhớ (Bảng 3.3).",
   "Hiện trạng dựa trên nhà hàng giả định. Nguyên nhân: nhóm chưa khảo sát tại một nhà hàng thật.",
   "Chưa có kiểm thử giao diện tự động và kiểm thử tải trên MySQL. Nguyên nhân: nhóm dành thời gian cho kiểm thử nghiệp vụ và API trước."])
H2("5.3. Hướng mở rộng tương lai")
B([("Gọi món bằng mã QR tại bàn: ", "khách tự chọn món, phục vụ chỉ xác nhận; dùng lại XL-03."), ("Quản lý kho: ", "định lượng nguyên liệu theo món, tự ngừng bán khi hết."), ("Hoàn tiền VNPay và lưu phiên ngoài bộ nhớ: ", "cần có trước khi dùng thật.")])

# ================= PHAN CUOI =================
H1("TÀI LIỆU THAM KHẢO")
for i, t in enumerate(["I. Sommerville, Software Engineering, 10th Edition, Pearson, 2015.", "K. Schwaber, J. Sutherland, The Scrum Guide, 2020. https://scrumguides.org", "S. Brown, The C4 model for visualising software architecture. https://c4model.com",
    "Spring Boot Reference Documentation. https://docs.spring.io/spring-boot/", "MySQL 8.0 Reference Manual. https://dev.mysql.com/doc/refman/8.0/en/", "VNPay, Tài liệu tích hợp cổng thanh toán (sandbox). https://sandbox.vnpayment.vn/apis/",
    "GitHub Actions Documentation. https://docs.github.com/actions", "Docker Compose Documentation. https://docs.docker.com/compose/", "Semantic Versioning 2.0.0. https://semver.org", "PIT Mutation Testing. https://pitest.org"], 1):
    q = doc.add_paragraph(f"[{i}] {t}"); q.alignment = WD_ALIGN_PARAGRAPH.LEFT
H1("PHỤ LỤC A. TỪ ĐIỂN DỮ LIỆU")
P("Các bảng HoaDon và ChiTietHoaDon đã mô tả ở mục 3.2.3.")
BANG("Bảng A.1. Thuộc tính của KhuVuc", TT, [("1", "maKV", "Khóa chính", "Số nguyên", "Lớn hơn 0, tự tăng", "Định danh khu vực"), ("2", "tenKV", "Duy nhất", "Chuỗi (50)", "Không trống", "Tên khu vực")], RT)
BANG("Bảng A.2. Thuộc tính của Ban", TT, [("1", "maBan", "Khóa chính", "Số nguyên", "Lớn hơn 0, tự tăng", "Định danh bàn"), ("2", "tenBan", "Thường", "Chuỗi (30)", "Không trùng trong khu vực", "Tên bàn"), ("3", "soGhe", "Thường", "Số nguyên", "1 đến 20", "Số ghế"), ("4", "khuVuc", "Khóa ngoại", "Số nguyên", "Có trong KhuVuc", "Khu vực chứa bàn"), ("5", "trangThai", "Thường", "Liệt kê", "TRONG, CO_KHACH", "Tình trạng bàn")], RT)
BANG("Bảng A.3. Thuộc tính của MonAn", TT, [("1", "maMon", "Khóa chính", "Số nguyên", "Lớn hơn 0, tự tăng", "Định danh món"), ("2", "tenMon", "Thường", "Chuỗi", "1–100 ký tự, không trùng", "Tên món"), ("3", "donGia", "Thường", "Thập phân", "Trên 0 đến 10.000.000, không lẻ", "Giá hiện tại"), ("4", "conBan", "Thường", "Đúng/Sai", "Đúng hoặc Sai", "Còn bán hay không")], RT)
BANG("Bảng A.4. Thuộc tính của NhanVien", TT, [("1", "maNV", "Khóa chính", "Số nguyên", "Lớn hơn 0, tự tăng", "Định danh nhân viên"), ("2", "tenDangNhap", "Duy nhất", "Chuỗi (50)", "3–50 ký tự: chữ, số, dấu chấm, gạch dưới", "Tên đăng nhập"), ("3", "matKhauHash", "Thường", "Chuỗi", "Bản băm BCrypt", "Mật khẩu đã băm"), ("4", "hoTen", "Thường", "Chuỗi (100)", "1–100 ký tự", "Họ tên"), ("5", "vaiTro", "Thường", "Liệt kê", "QUAN_LY, THU_NGAN, PHUC_VU, BEP", "Vai trò"), ("6", "hoatDong", "Thường", "Đúng/Sai", "Sai là bị khóa", "Tài khoản dùng được")], RT)
BANG("Bảng A.5. Thuộc tính của GiaoDichVnPay", TT, [("1", "maGiaoDich", "Khóa chính", "Chuỗi (40)", "maHD, ngày giờ và 3 số ngẫu nhiên", "Mã gửi sang VNPay"), ("2", "maHD", "Tham chiếu", "Số nguyên", "Mã của HoaDon", "Hóa đơn được trả"), ("3", "giamGiaPhanTram", "Thường", "Số nguyên", "0 đến 50", "% giảm lúc tạo"), ("4", "soTien", "Thường", "Thập phân", "Lớn hơn 0", "Số tiền phải trả"), ("5", "thuNgan", "Thường", "Chuỗi", "Họ tên nhân viên", "Người tạo"), ("6", "taoLuc, capNhatLuc", "Thường", "Ngày giờ", "capNhatLuc trống khi chờ", "Lúc tạo, lúc có kết quả"), ("7", "trangThai", "Thường", "Liệt kê", "CHO_THANH_TOAN, THANH_CONG, THAT_BAI", "Tình trạng"), ("8", "maPhanHoi, maGiaoDichVnp, nganHang", "Thường", "Chuỗi", "Do VNPay trả về", "Thông tin đối soát")], RT)
H1("PHỤ LỤC B. BỘ TEST CASE ĐẦY ĐỦ")
P(f"{len(CHINH)} ca tiêu biểu đã có ở Bảng 4.9. Bảng dưới là {len(TC)-len(CHINH)} ca còn lại, cùng lần chạy.")
BANG("Bảng B.1. Các test case còn lại", COT, [dong_tc(m) for m in TC if m not in CHINH], RC)
BANG("Bảng B.2. Kiểm thử tự động theo lớp", ["Lớp kiểm thử", "Nội dung", "Số ca"], [("AuthServiceTest", "Đăng nhập, khóa, đăng xuất", "4"), ("BanServiceTest", "Khu vực và bàn", "5"), ("GoiMonServiceTest", "Mở bàn, gọi món, xóa món, hủy bàn", "7"), ("BepServiceTest", "Trạng thái món", "4"), ("ThanhToanServiceTest", "Tính tiền, chặn thanh toán", "6"), ("TinhTienKhoaHanhViTest", "Khóa hành vi phần tính tiền", "15"), ("BaoCaoServiceTest", "Doanh thu, món bán chạy", "3"), ("MonAnServiceTest", "Thực đơn", "6"), ("NhanVienServiceTest", "Tài khoản, vai trò", "6"), ("VnPayServiceTest", "Chữ ký, số tiền, chống ghi nhận lặp", "7"), ("ChatbotServiceTest", "Hiểu câu hỏi, quyền", "8"), ("LuongPhucVuApiTest", "API: 401, 403, 409, 400, 404 và trọn luồng", "6"), ("BackendApplicationTests", "Khởi động ứng dụng", "1"), (("Tổng",), "", ("78",))], [5.5, 7.5, 2.5])
H1("PHỤ LỤC C. HƯỚNG DẪN SỬ DỤNG")
P("Mở http://localhost:5173 sau khi dựng theo mục 4.1.2. Bốn tài khoản mẫu là quanly, thungan, phucvu, bep; mật khẩu thử ghi trong README.md.")
BANG("Bảng C.1. Các thao tác thường dùng", ["Vai trò", "Muốn", "Cách làm"], [("Phục vụ", "Mở bàn", "Sơ đồ bàn, chọn bàn trống, bấm Mở bàn"), ("Phục vụ", "Gọi món", "Chọn bàn có khách, chọn món, số lượng, ghi chú, bấm Gọi món"), ("Phục vụ", "Bỏ món gọi nhầm", "Bấm Xóa ở dòng món còn Chờ làm"), ("Bếp", "Làm món", "Bấm Bắt đầu làm, khi xong bấm Xong"), ("Thu ngân", "Thu tiền", "Chọn bàn, bấm Thanh toán, nhập giảm giá, chọn hình thức, xác nhận, in hóa đơn"), ("Quản lý", "Xem doanh thu", "Báo cáo, chọn 7 ngày, 30 ngày hoặc khoảng tùy chọn"), ("Quản lý", "Đổi giá, ngừng bán", "Thực đơn, sửa giá hoặc gạt công tắc"), ("Quản lý", "Khóa tài khoản", "Nhân viên, bấm Khóa ở dòng cần khóa"), ("Mọi người", "Hỏi nhanh", "Bấm nút chatbot, gõ câu hỏi, ví dụ “giá phở bò”")], [2.6, 3.8, 9.1])
HINH("16_tong_quan.jpg", "Hình C.1. MH-02 Tổng quan", 12); HINH("07_quan_ly_ban.jpg", "Hình C.2. MH-09 Quản lý khu vực, bàn", 12); HINH("09_nhan_vien.jpg", "Hình C.3. MH-11 Quản lý nhân viên", 12); HINH("10_chatbot.jpg", "Hình C.4. MH-12 Chatbot", 12)
# ---------------- Chan trang: so trang ----------------
def chan_trang(section, kieu, bat_dau=1):
    section.footer.is_linked_to_previous = False
    ft = section.footer.paragraphs[0]; ft.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for r in list(ft.runs): r._r.getparent().remove(r._r)
    them_truong(ft, "PAGE", "1")
    sp = section._sectPr; pg = sp.find(qn("w:pgNumType"))
    if pg is None:
        pg = OxmlElement("w:pgNumType"); sp.append(pg)
    pg.set(qn("w:fmt"), kieu); pg.set(qn("w:start"), str(bat_dau))

s1, s2, s3 = doc.sections
s2.different_first_page_header_footer = False; s3.different_first_page_header_footer = False
chan_trang(s2, "lowerRoman"); chan_trang(s3, "decimal")
for s in (s2, s3):
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.top_margin = s.bottom_margin = Cm(2); s.left_margin, s.right_margin = Cm(3), Cm(2)

doc.core_properties.title = "Báo cáo đồ án Công nghệ phần mềm – Phần mềm quản lý nhà hàng – Nhóm 10"
doc.core_properties.author = "Nhóm 10 – Lương Trí Thuần, Trương Thế Tài, Trần Vũ Luân"
doc.save(OUT)
print("Da luu:", OUT)
