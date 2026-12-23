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
pf.line_spacing = 1.5; pf.space_after = Pt(6); pf.space_before = Pt(0)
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
    st[name].paragraph_format.line_spacing = 1.5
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
s = kieu_moi("O_Bang", 11.5, align=WD_ALIGN_PARAGRAPH.LEFT)
s.paragraph_format.space_before = Pt(1); s.paragraph_format.space_after = Pt(1); s.paragraph_format.line_spacing = 1.1
s = kieu_moi("Code", 10, align=WD_ALIGN_PARAGRAPH.LEFT)
s.font.name = "Consolas"; s.element.rPr.rFonts.set(qn("w:ascii"), "Consolas"); s.element.rPr.rFonts.set(qn("w:hAnsi"), "Consolas")
s.paragraph_format.space_after = Pt(0); s.paragraph_format.space_before = Pt(0); s.paragraph_format.line_spacing = 1.0

# ---------------- Ham tien ich ----------------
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
    r = p.add_run(text); r.italic = italic
    if size: r.font.size = Pt(size)
    if align is not None: p.alignment = align
    if indent and align is None: p.paragraph_format.first_line_indent = Cm(1)
    if space_after is not None: p.paragraph_format.space_after = Pt(space_after)
    return p

def B(items, style="List Bullet"):
    for it in items:
        p = doc.add_paragraph(style=style)
        if isinstance(it, tuple):
            p.add_run(it[0]).bold = True; p.add_run(it[1])
        else:
            p.add_run(it)

def H1(t): return doc.add_heading(t, 1)
def H2(t): return doc.add_heading(t, 2)
def H3(t): return doc.add_heading(t, 3)

def to_nen(cell, mau):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:color"), "auto"); sh.set(qn("w:fill"), mau); tcPr.append(sh)

def BANG(chu_thich, tieu_de, dong, rong=None):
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
                p.add_run(str(v))
    if rong:
        for row in t.rows:
            for i, w in enumerate(rong):
                row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
    return t

def HINH(file, chu_thich, rong=14.5):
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

# ================= TRANG BIA =================
def bia_dong(t, size=13, bold=False, space=0, upper=False):
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(space); p.paragraph_format.line_spacing = 1.2
    r = p.add_run(t.upper() if upper else t); r.bold = bold; r.font.size = Pt(size)
    return p

bia_dong("BỘ GIÁO DỤC VÀ ĐÀO TẠO", 13, True)
bia_dong("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ TP. HỒ CHÍ MINH (HUTECH)", 13, True)
bia_dong("KHOA CÔNG NGHỆ THÔNG TIN", 13, True, 6)
bia_dong("———————————————", 13, False, 40)
bia_dong("BÁO CÁO ĐỒ ÁN", 18, True, 6)
bia_dong("HỌC PHẦN: CÔNG NGHỆ PHẦN MỀM", 15, True, 40)
bia_dong("ĐỀ TÀI", 14, False, 6)
bia_dong("PHẦN MỀM QUẢN LÝ NHÀ HÀNG", 24, True, 4)
bia_dong("(Java Spring Boot + React, quản lý dự án theo Scrum trên Jira)", 13, False, 50)

tb = doc.add_table(rows=0, cols=2); tb.alignment = WD_TABLE_ALIGNMENT.CENTER
for a, b in (("Giảng viên hướng dẫn:", "Nguyễn Hữu Trung"),
             ("Nhóm thực hiện:", "Nhóm 10"),
             ("Lương Trí Thuần", "MSSV: 2410060364 – Trưởng nhóm (PM)"),
             ("Trương Thế Tài", "MSSV: 2410060393 – Lập trình viên (DEV)"),
             ("Trần Vũ Luân", "MSSV: 2410060399 – Phân tích nghiệp vụ (BA)")):
    c = tb.add_row().cells
    c[0].text = a; c[1].text = b
    for cc in c:
        cc.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.LEFT
        cc.paragraphs[0].paragraph_format.space_after = Pt(2)
    c[0].paragraphs[0].runs[0].bold = True
    c[0].width = Cm(6); c[1].width = Cm(9)
for _ in range(5):
    doc.add_paragraph().paragraph_format.space_after = Pt(0)
bia_dong("TP. Hồ Chí Minh, tháng 12 năm 2026", 13, False)

# ================= SECTION 2: phan dau (so La Ma) =================
doc.add_section(WD_SECTION.NEW_PAGE)

p = doc.add_paragraph("LỜI CẢM ƠN", style="TieuDeKhongSo"); p.paragraph_format.page_break_before = False
P("Nhóm 10 xin chân thành cảm ơn giảng viên phụ trách học phần Công nghệ phần mềm đã hướng dẫn nhóm "
  "trong suốt quá trình thực hiện đồ án: từ cách tổ chức dự án theo Scrum, cách viết user story và tiêu chí "
  "nghiệm thu, cho tới cách dùng Jira và GitHub để làm việc nhóm như một đội phát triển phần mềm thật.")
P("Qua đồ án, các thành viên không chỉ viết được một phần mềm chạy được, mà còn trải qua đầy đủ vòng đời "
  "phát triển: lập kế hoạch, phân tích yêu cầu, thiết kế, lập trình, kiểm thử, phát hành và viết tài liệu. "
  "Những khó khăn gặp phải (cấu hình môi trường, xung đột mã nguồn, lỗi khi triển khai trên Codespaces) "
  "cũng là những bài học thực tế mà nhóm khó có được nếu chỉ học lý thuyết.")
P("Do thời gian và kinh nghiệm còn hạn chế, báo cáo không tránh khỏi thiếu sót. Nhóm rất mong nhận được "
  "góp ý của thầy/cô để hoàn thiện sản phẩm và kỹ năng của mình hơn.")
P("TP. Hồ Chí Minh, tháng 12 năm 2026", align=WD_ALIGN_PARAGRAPH.RIGHT, italic=True)
P("Nhóm 10", align=WD_ALIGN_PARAGRAPH.RIGHT, italic=True)

doc.add_paragraph("MỤC LỤC", style="TieuDeKhongSo")
them_truong(doc.add_paragraph(), 'TOC \\o "1-3" \\h \\z \\u', "Mục lục sẽ được cập nhật khi mở bằng Word.")

doc.add_paragraph("DANH MỤC HÌNH", style="TieuDeKhongSo")
them_truong(doc.add_paragraph(), 'TOC \\h \\z \\t "ChuThichHinh,1"', "Danh mục hình.")
doc.add_paragraph("DANH MỤC BẢNG", style="TieuDeKhongSo")
them_truong(doc.add_paragraph(), 'TOC \\h \\z \\t "ChuThichBang,1"', "Danh mục bảng.")

doc.add_paragraph("DANH MỤC TỪ VIẾT TẮT", style="TieuDeKhongSo")
BANG("Bảng 0.1. Các từ viết tắt dùng trong báo cáo", ["Viết tắt", "Ý nghĩa"], [
    ("API", "Application Programming Interface – giao diện lập trình ứng dụng"),
    ("BA", "Business Analyst – người phân tích nghiệp vụ"),
    ("CSDL", "Cơ sở dữ liệu"),
    ("CRUD", "Create, Read, Update, Delete – thêm, xem, sửa, xóa"),
    ("DEV", "Developer – lập trình viên"),
    ("ERD", "Entity Relationship Diagram – sơ đồ thực thể liên kết"),
    ("HĐ", "Hóa đơn"),
    ("IPN", "Instant Payment Notification – thông báo kết quả thanh toán từ VNPay về máy chủ"),
    ("JPA", "Java Persistence API"),
    ("PM", "Project Manager – quản lý dự án"),
    ("PR", "Pull Request – yêu cầu gộp mã nguồn trên GitHub"),
    ("REST", "Representational State Transfer – kiểu thiết kế API qua HTTP"),
    ("SP", "Story Point – điểm ước lượng độ lớn công việc"),
    ("UAT", "User Acceptance Test – kiểm thử chấp nhận của người dùng"),
    ("UI", "User Interface – giao diện người dùng"),
    ("VAT", "Thuế giá trị gia tăng"),
], [3, 12.5])

# ================= SECTION 3: noi dung (so A Rap) =================
doc.add_section(WD_SECTION.NEW_PAGE)

# ---------------- CHUONG 1 ----------------
h = H1("CHƯƠNG 1. TỔNG QUAN ĐỀ TÀI"); h.paragraph_format.page_break_before = False
H2("1.1. Lý do chọn đề tài")
P("Một nhà hàng vừa và nhỏ thường vận hành bằng giấy ghi món, phiếu bếp viết tay và máy tính cầm tay ở quầy "
  "thu ngân. Cách làm này gây ra những vấn đề quen thuộc: phục vụ ghi sai hoặc thất lạc phiếu, bếp không biết "
  "món nào gọi trước, thu ngân cộng tiền nhầm, chủ nhà hàng không biết hôm nay bán được bao nhiêu và món nào "
  "bán chạy nếu không ngồi cộng sổ cuối ngày.")
P("Nhóm chọn đề tài “Phần mềm quản lý nhà hàng” vì đây là bài toán có nghiệp vụ rõ ràng, nhiều vai trò người "
  "dùng (phục vụ, bếp, thu ngân, quản lý) và có luồng dữ liệu xuyên suốt từ lúc khách vào bàn tới lúc thanh "
  "toán. Bài toán đủ lớn để chia thành nhiều user story và nhiều sprint, phù hợp để áp dụng quy trình Scrum "
  "theo yêu cầu của học phần Công nghệ phần mềm, nhưng vẫn vừa sức một nhóm ba người trong một học kỳ.")

H2("1.2. Mục tiêu")
P("Mục tiêu sản phẩm: xây dựng một ứng dụng web giúp nhà hàng số hóa toàn bộ quy trình phục vụ tại chỗ:")
B(["Phục vụ xem sơ đồ bàn theo khu vực, mở bàn và gọi món ngay trên máy tính hoặc máy tính bảng.",
   "Bếp nhận danh sách món cần làm theo đúng thứ tự gọi, cập nhật trạng thái và được cảnh báo khi món chờ quá lâu.",
   "Thu ngân tính tiền tự động (giảm giá, VAT 8%), chọn hình thức thanh toán, in hóa đơn, thanh toán trực tuyến qua VNPay.",
   "Quản lý xem báo cáo doanh thu theo ngày, món bán chạy, và quản trị bàn, thực đơn, nhân viên.",
   "Có chatbot hỗ trợ nhân viên tra cứu nhanh: giá món, bàn trống, món đang chờ bếp, doanh thu."])
P("Mục tiêu học tập: áp dụng quy trình Scrum vào một dự án thật – lập product backlog, chia sprint, ước lượng "
  "bằng story point, quản lý công việc trên Jira, quản lý mã nguồn bằng Git/GitHub theo mô hình nhánh "
  "feature – develop – main, có review qua Pull Request, viết kiểm thử tự động và tài liệu hướng dẫn.")

H2("1.3. Phạm vi")
P("Trong phạm vi đồ án, phần mềm phục vụ một nhà hàng (một chi nhánh), khách ăn tại chỗ. Các chức năng "
  "giao hàng, đặt bàn trực tuyến, quản lý kho nguyên liệu, chấm công và tích điểm khách hàng nằm ngoài phạm "
  "vi và được ghi nhận ở phần hướng phát triển.")
BANG("Bảng 1.1. Phạm vi chức năng của đề tài", ["Trong phạm vi", "Ngoài phạm vi"], [
    ("Đăng nhập, phân quyền theo 4 vai trò", "Đặt bàn trực tuyến cho khách"),
    ("Sơ đồ bàn, mở bàn, gọi món, ghi chú món", "Giao hàng, ứng dụng di động cho khách"),
    ("Màn hình bếp, trạng thái món", "Quản lý kho, định lượng nguyên liệu"),
    ("Thanh toán: giảm giá, VAT, 4 hình thức, VNPay sandbox", "Cổng VNPay thật (môi trường production)"),
    ("Báo cáo doanh thu, món bán chạy", "Báo cáo lãi lỗ, chi phí"),
    ("Quản lý khu vực, bàn, thực đơn, nhân viên", "Chấm công, tính lương"),
    ("Chatbot hỗ trợ nhân viên", "Chăm sóc khách hàng, tích điểm"),
], [7.75, 7.75])

H2("1.4. Đối tượng sử dụng")
BANG("Bảng 1.2. Các vai trò người dùng", ["Vai trò", "Mô tả công việc trên hệ thống"], [
    (("Phục vụ"), "Xem sơ đồ bàn, mở bàn khi khách vào, gọi món kèm ghi chú (ít cay, không hành…), xóa món khi bếp chưa làm, hủy bàn khi khách đi mà chưa gọi món."),
    (("Bếp"), "Xem danh sách món chờ làm theo thứ tự gọi, bấm “Bắt đầu làm” rồi “Xong”; món chờ quá 15 phút được tô cảnh báo."),
    (("Thu ngân"), "Xem tạm tính, nhập giảm giá, chọn hình thức thanh toán (tiền mặt, chuyển khoản, thẻ, VNPay), in hóa đơn."),
    (("Quản lý"), "Có toàn quyền: xem báo cáo doanh thu, quản lý khu vực – bàn, thực đơn, tài khoản nhân viên và vai trò; làm được việc của thu ngân."),
], [3, 12.5])

H2("1.5. Công nghệ sử dụng")
BANG("Bảng 1.3. Công nghệ và công cụ", ["Thành phần", "Công nghệ", "Lý do chọn"], [
    ("Backend", "Java 21, Spring Boot 4.1 (Web MVC, Data JPA, Validation)", "Phổ biến trong doanh nghiệp, có sẵn tầng Controller – Service – Repository rõ ràng, dễ viết test."),
    ("Frontend", "React 18, Vite 4.5, Material UI 9", "Tách giao diện khỏi máy chủ, Vite khởi động nhanh, Material UI có sẵn nền tảng theme và thành phần giao diện."),
    ("CSDL", "H2 (mặc định), MySQL 8 (profile mysql)", "H2 chạy trong bộ nhớ, không cần cài đặt khi demo; MySQL để lưu dữ liệu lâu dài."),
    ("Bảo mật", "BCrypt (spring-security-crypto), token phiên", "Mật khẩu không lưu dạng thô; token hết hạn sau 8 giờ."),
    ("Thanh toán", "VNPay sandbox (HMAC-SHA512)", "Cổng thanh toán phổ biến tại Việt Nam, có môi trường thử miễn phí."),
    ("Kiểm thử", "JUnit 5, Spring Boot Test", "Kiểm thử tự động từng quy tắc nghiệp vụ ở tầng Service."),
    ("Quản lý dự án", "Jira Software (Scrum), GitHub", "Quản lý backlog, sprint, story point; quản lý mã nguồn và review qua Pull Request."),
    ("Môi trường", "GitHub Codespaces, Docker Compose", "Chạy thử toàn bộ hệ thống trên trình duyệt, không cần cài gì trên máy."),
], [2.6, 5.4, 7.5])

H2("1.6. Phương pháp thực hiện")
P("Nhóm áp dụng mô hình Scrum với các sprint ngắn từ 1 đến 3 tuần. Mỗi chức năng được viết thành một user "
  "story trên Jira, có tiêu chí nghiệm thu rõ ràng; lập trình viên làm trên một nhánh Git riêng mang mã issue, "
  "mở Pull Request để trưởng nhóm review, chạy kiểm thử rồi mới gộp vào nhánh develop. Cuối mỗi giai đoạn, "
  "nhánh develop được phát hành sang main bằng một Pull Request phát hành.")
P("So với mô hình thác nước, Scrum cho phép nhóm có sản phẩm chạy được ngay từ sprint đầu và điều chỉnh "
  "yêu cầu giữa chừng. Thực tế dự án đã có những thay đổi như vậy: chatbot ban đầu dùng AI trả phí, sau đó "
  "được viết lại theo luật để không phụ thuộc chi phí; giao diện được làm lại theo mẫu Mantis ở sprint 2, sau đó thiết kế lại sang nền tối ở KAN-46.")

# ---------------- CHUONG 2 ----------------
H1("CHƯƠNG 2. QUẢN LÝ DỰ ÁN")
H2("2.1. Tổ chức nhóm")
BANG("Bảng 2.1. Thành viên và vai trò", ["Thành viên", "MSSV", "Vai trò Scrum", "Trách nhiệm chính"], [
    ("Lương Trí Thuần", "2410060364", "Trưởng nhóm, PM (kiêm Scrum Master, Product Owner)", "Lập kế hoạch, chia sprint, quản lý Jira, review và duyệt Pull Request, phát hành, chuẩn bị báo cáo và demo."),
    ("Trương Thế Tài", "2410060393", "Lập trình viên (DEV)", "Thiết kế và lập trình backend, frontend; viết kiểm thử tự động; sửa lỗi; cấu hình Codespaces, MySQL."),
    ("Trần Vũ Luân", "2410060399", "Phân tích nghiệp vụ (BA)", "Viết user story và tiêu chí nghiệm thu, đặc tả use case, thiết kế ERD, viết test case, kiểm thử nghiệm thu."),
], [3.3, 2.3, 3.6, 6.3])
P("Với nhóm ba người, mỗi người giữ một vai trò chính nhưng vẫn hỗ trợ nhau: PM tham gia review mã nguồn và "
  "kiểm thử, BA tham gia kiểm thử nghiệm thu từng chức năng, DEV góp ý khi BA viết tiêu chí nghiệm thu để "
  "đảm bảo tiêu chí kiểm tra được.")

H2("2.2. Công cụ quản lý")
B([("Jira Software (project KAN): ", "quản lý Epic, Story, Task, Sprint, Story Point, bảng Kanban, Timeline và báo cáo Sprint."),
   ("GitHub (ThuanTOM/nhom10-quan-ly-nha-hang): ", "lưu mã nguồn công khai, quản lý nhánh, Pull Request và review."),
   ("GitHub Codespaces: ", "môi trường chạy thử dùng chung, giúp thành viên và giảng viên mở ứng dụng mà không cần cài Java, Node.js hay MySQL."),
   ("README.md: ", "tài liệu hướng dẫn chạy dự án từng bước, xử lý lỗi thường gặp, tài khoản mẫu.")])

H2("2.3. Product Backlog")
P("Product backlog được chia thành 6 Epic theo nhóm chức năng. Mỗi Epic gồm các Story (chức năng người "
  "dùng thấy được) và Task (việc kỹ thuật, việc PM/BA). Theo kế hoạch 3 sprint, dự án có 6 Epic và 36 issue con; KAN-46 (thiết kế lại giao diện) được bổ sung sau.")
BANG("Bảng 2.2. Danh sách Epic", ["Mã", "Epic", "Các issue chính"], [
    ("KAN-4", "EP1 – Xác thực và phân quyền", "KAN-11 Đăng nhập theo vai trò"),
    ("KAN-5", "EP2 – Quản lý danh mục", "KAN-12 API món ăn, KAN-13 Bàn và khu vực, KAN-18 Thực đơn, KAN-19 Nhân viên"),
    ("KAN-6", "EP3 – Gọi món và bếp", "KAN-14 Sơ đồ bàn và gọi món, KAN-15 Màn hình bếp"),
    ("KAN-7", "EP4 – Thanh toán và báo cáo", "KAN-16 Thanh toán hóa đơn, KAN-17 Báo cáo doanh thu"),
    ("KAN-20", "EP5 – Chatbot hỗ trợ và thanh toán trực tuyến", "KAN-21, KAN-24 Chatbot; KAN-22 VNPay; KAN-37 Nghiệm thu VNPay"),
    ("KAN-28", "EP6 – Triển khai, giao diện và tài liệu", "KAN-23 Codespaces, KAN-25 MySQL, KAN-26 Giao diện Mantis, KAN-27 README, KAN-43…45 sửa lỗi, KAN-46 thiết kế lại giao diện"),
], [1.8, 5.2, 8.5])
P("Mỗi story có tiêu chí nghiệm thu viết dưới dạng điều kiện kiểm tra được. Ví dụ với KAN-16 “Thanh toán "
  "hóa đơn”: (1) giảm giá tối đa 50%; (2) VAT 8% tính trên số tiền sau giảm; (3) làm tròn đến đồng; (4) chỉ "
  "thanh toán được khi bếp đã làm xong tất cả món; (5) thanh toán xong bàn trở về trạng thái trống; (6) in "
  "được hóa đơn. Mỗi điều kiện sau đó trở thành ít nhất một ca kiểm thử tự động.")

H2("2.4. Kế hoạch Sprint")
P("Dự án chia thành ba sprint. Sprint 1 xây dựng các chức năng lõi để nhà hàng vận hành được; Sprint 2 bổ "
  "sung tính năng nâng cao, triển khai và hoàn thiện giao diện; Sprint 3 dành cho phân tích – kiểm thử – "
  "nghiệm thu và chuẩn bị bảo vệ.")
BANG("Bảng 2.3. Tổng hợp các sprint", ["Sprint", "Thời gian", "Mục tiêu", "Số việc", "Story point", "Trạng thái"], [
    ("Sprint 1", "19/11 – 09/12/2026", "EP1–EP4: đăng nhập, danh mục, gọi món – bếp, thanh toán, báo cáo", "12", "55", "Hoàn thành"),
    ("Sprint 2", "10/12 – 17/12/2026", "EP5–EP6: chatbot, VNPay, MySQL, Codespaces, giao diện Mantis, README, sửa 3 lỗi", "12", "47", "Hoàn thành"),
    ("Sprint 3", "18/12 – 31/12/2026", "Use case, ERD, test case, nghiệm thu, retrospective, demo và báo cáo", "12", "32", "Đang thực hiện"),
], [1.7, 2.9, 6.0, 1.4, 1.7, 1.8])
P("Story point được ước lượng theo dãy Fibonacci (1, 2, 3, 5, 8). Các chức năng có nhiều quy tắc nghiệp vụ "
  "và nhiều màn hình như gọi món (KAN-14), thanh toán (KAN-16), chatbot (KAN-21), VNPay (KAN-22) và giao "
  "diện mới (KAN-26) được 8 điểm; các việc nhỏ như sửa lỗi giao diện hay biên bản họp được 1–2 điểm.")
BANG("Bảng 2.4. Ước lượng story point các chức năng chính", ["Issue", "Nội dung", "SP", "Sprint"], [
    ("KAN-8", "Khởi tạo project Spring Boot + React, đẩy lên GitHub", "3", "1"),
    ("KAN-11", "Đăng nhập theo vai trò", "5", "1"),
    ("KAN-12", "API danh sách món ăn", "3", "1"),
    ("KAN-13", "Quản lý bàn và khu vực", "5", "1"),
    ("KAN-14", "Sơ đồ bàn và gọi món", "8", "1"),
    ("KAN-15", "Màn hình bếp", "5", "1"),
    ("KAN-16", "Thanh toán hóa đơn", "8", "1"),
    ("KAN-17", "Báo cáo doanh thu theo ngày", "5", "1"),
    ("KAN-18", "Quản lý thực đơn", "5", "1"),
    ("KAN-19", "Quản lý nhân viên và tài khoản", "5", "1"),
    ("KAN-21", "Chatbot hỗ trợ nhân viên", "8", "2"),
    ("KAN-22", "Thanh toán trực tuyến VNPay sandbox", "8", "2"),
    ("KAN-23", "Chạy thử trên GitHub Codespaces", "3", "2"),
    ("KAN-24", "Chatbot tự viết theo luật", "5", "2"),
    ("KAN-25", "Lưu dữ liệu lâu dài bằng MySQL", "5", "2"),
    ("KAN-26", "Giao diện theo mẫu Mantis", "8", "2"),
    ("KAN-27", "README hướng dẫn chạy dự án", "2", "2"),
], [2, 10, 1.5, 2])

H2("2.5. Theo dõi tiến độ trên Jira")
P("Toàn bộ công việc được theo dõi trên Jira. Bảng Timeline cho thấy các Epic xếp theo thời gian cùng ba "
  "sprint; Backlog thể hiện sprint đang chạy cùng story point của từng việc; mỗi issue đi qua các cột "
  "To Do → In Progress → In Review → Done trên Board.")
HINH("12_jira_timeline.jpg", "Hình 2.1. Timeline các Epic và Sprint trên Jira")
HINH("13_jira_backlog.jpg", "Hình 2.2. Sprint 3 trên Backlog của Jira, có story point từng việc")
P("Tốc độ (velocity) của nhóm ở Sprint 1 là 55 điểm trong 3 tuần, Sprint 2 là 47 điểm trong 1 tuần. "
  "Sprint 2 đạt tốc độ cao hơn vì nền tảng (cấu trúc project, phân quyền, mẫu API) đã có từ Sprint 1, các "
  "chức năng mới chủ yếu dựa trên những gì đã xây dựng.")

H2("2.6. Quy trình quản lý mã nguồn")
P("Nhóm dùng mô hình nhánh rút gọn từ Git Flow: nhánh main chứa bản đã phát hành, nhánh develop chứa bản "
  "tích hợp, mỗi issue làm trên một nhánh feature/KAN-xx. Tên nhánh, tiêu đề commit và Pull Request đều mang "
  "mã issue để Jira tự liên kết mã nguồn với công việc.")
HINH("sd_quy_trinh_git.png", "Hình 2.3. Quy trình làm một chức năng từ Jira tới GitHub")
HINH("11_github_pr.jpg", "Hình 2.4. Danh sách Pull Request đã gộp trên GitHub")
P("Mỗi Pull Request có mô tả thay đổi, danh sách việc cần kiểm tra và kết quả chạy kiểm thử. Trưởng nhóm "
  "review trước khi gộp; không ai commit thẳng lên main. Kết quả: lịch sử commit của dự án sạch, đọc được "
  "theo từng chức năng, và luôn có thể quay về bất kỳ bản phát hành nào.")

H2("2.7. Quản lý rủi ro")
BANG("Bảng 2.5. Bảng quản lý rủi ro", ["Rủi ro", "Ảnh hưởng", "Biện pháp đã áp dụng"], [
    ("Máy của thành viên không cài được đủ Java 21, Node.js, MySQL", "Không chạy được dự án để làm và kiểm thử", "Dựng môi trường GitHub Codespaces (KAN-23); H2 trong bộ nhớ là CSDL mặc định, không cần cài MySQL."),
    ("Chatbot dùng AI trả phí", "Phát sinh chi phí, lộ khóa API, demo hỏng khi hết hạn mức", "Viết lại chatbot theo luật (KAN-24), chế độ AI chỉ là tùy chọn và tự quay về bot khi lỗi."),
    ("Lộ thông tin bí mật (khóa VNPay, mật khẩu CSDL)", "Mất an toàn tài khoản", "Đọc cấu hình từ biến môi trường, không commit khóa thật; tài liệu chỉ ghi tên biến."),
    ("Lỗi chỉ xuất hiện khi triển khai (VPN, cổng chuyển tiếp)", "Demo thất bại", "Ghi lại và sửa (KAN-45 lỗi 502 trên Codespaces), đưa vào mục “Xử lý lỗi thường gặp” của README."),
    ("Xung đột mã khi nhiều người cùng sửa", "Mất thời gian gộp, dễ sinh lỗi", "Mỗi issue một nhánh, PR nhỏ, gộp thường xuyên vào develop."),
], [4.3, 4, 7.2])

H2("2.8. Nhận xét sau các sprint")
P("Sprint 1 hoàn thành đủ 12 việc đã cam kết. Điểm làm tốt: chia story nhỏ, mỗi story có kiểm thử tự động "
  "đi kèm nên ít lỗi hồi quy. Điểm cần cải thiện: giao diện ban đầu đơn giản, chưa thống nhất bố cục giữa "
  "các trang – được đưa vào backlog và xử lý ở KAN-26.")
P("Sprint 2 hoàn thành 12 việc, trong đó có 3 lỗi phát sinh sau khi đổi giao diện (KAN-43 ghi chú tràn ô, "
  "KAN-44 chữ nút bị viết hoa, KAN-45 lỗi 502 trên Codespaces). Bài học: sau mỗi thay đổi lớn về giao diện "
  "cần có một vòng kiểm thử trên đúng môi trường demo trước khi phát hành.")
P("Sprint 3 tập trung vào tài liệu và nghiệm thu: BA hoàn thiện use case, ERD và test case; PM tổ chức "
  "review, retrospective và chuẩn bị demo, báo cáo cuối kỳ.")

# ---------------- CHUONG 3 ----------------
H1("CHƯƠNG 3. PHÂN TÍCH YÊU CẦU")
H2("3.1. Yêu cầu chức năng")
BANG("Bảng 3.1. Danh sách yêu cầu chức năng", ["Mã", "Yêu cầu", "Vai trò", "Issue"], [
    ("YC01", "Đăng nhập bằng tên đăng nhập và mật khẩu; menu hiển thị theo vai trò; đăng xuất", "Tất cả", "KAN-11"),
    ("YC02", "Xem sơ đồ bàn theo khu vực, màu theo trạng thái (trống / có khách)", "Phục vụ, Thu ngân, Quản lý", "KAN-14"),
    ("YC03", "Mở bàn; gọi món kèm số lượng, ghi chú; xóa món chưa làm; hủy bàn chưa gọi món", "Phục vụ, Quản lý", "KAN-14"),
    ("YC04", "Xem món chờ làm theo thứ tự gọi; chuyển trạng thái Bắt đầu làm / Xong; cảnh báo chờ quá 15 phút; tự làm mới 5 giây", "Bếp, Quản lý", "KAN-15"),
    ("YC05", "Tính tạm tính, giảm giá (≤ 50%), VAT 8%, tổng tiền; chọn hình thức; in hóa đơn", "Thu ngân, Quản lý", "KAN-16"),
    ("YC06", "Thanh toán trực tuyến qua VNPay sandbox", "Thu ngân, Quản lý", "KAN-22"),
    ("YC07", "Báo cáo doanh thu theo khoảng ngày, biểu đồ cột, món bán chạy", "Quản lý", "KAN-17"),
    ("YC08", "Quản lý khu vực và bàn", "Quản lý", "KAN-13"),
    ("YC09", "Quản lý thực đơn: thêm, sửa giá, ngừng bán, bán lại", "Quản lý", "KAN-18"),
    ("YC10", "Quản lý nhân viên: tạo tài khoản, đổi vai trò, khóa/mở khóa, đặt lại mật khẩu", "Quản lý", "KAN-19"),
    ("YC11", "Chatbot trả lời câu hỏi về giá món, bàn trống, bếp, doanh thu (chỉ Quản lý), giờ mở cửa, cách dùng", "Tất cả", "KAN-21, KAN-24"),
], [1.4, 8.6, 3.3, 2.2])

H2("3.2. Yêu cầu phi chức năng")
BANG("Bảng 3.2. Yêu cầu phi chức năng", ["Nhóm", "Yêu cầu"], [
    ("Bảo mật", "Mật khẩu băm BCrypt; mọi API nghiệp vụ yêu cầu token; mỗi API chỉ cho phép đúng vai trò; khóa tài khoản thì phiên đang mở bị hủy ngay."),
    ("Toàn vẹn dữ liệu", "Giá món được chốt tại thời điểm gọi (đổi giá sau không ảnh hưởng hóa đơn cũ); không xóa bàn đang có khách; không ghi nhận thanh toán VNPay hai lần."),
    ("Dễ dùng", "Giao diện tiếng Việt, thông báo lỗi rõ ràng; bếp không phải tải lại trang (tự làm mới); sơ đồ bàn trực quan theo màu."),
    ("Hiệu năng", "Thao tác thường gặp (mở bàn, gọi món, đổi trạng thái món) phản hồi dưới 1 giây trên máy cá nhân."),
    ("Khả năng triển khai", "Chạy được bằng 2 lệnh trên máy cá nhân hoặc mở Codespaces; đổi H2 sang MySQL chỉ bằng profile."),
    ("Khả năng bảo trì", "Mã nguồn chia tầng Controller – Service – Repository; quy tắc nghiệp vụ nằm ở Service và có kiểm thử tự động."),
], [3.3, 12.2])

H2("3.3. Sơ đồ use case")
P("Hệ thống có bốn tác nhân chính, đều là nhân viên của nhà hàng. Các use case dùng chung (đăng nhập, hỏi "
  "chatbot) được gắn cho tác nhân tổng quát “Nhân viên”; thanh toán qua VNPay là trường hợp mở rộng của "
  "use case thanh toán hóa đơn.")
HINH("sd_use_case.png", "Hình 3.1. Sơ đồ use case tổng quát", 15.8)

H2("3.4. Đặc tả một số use case chính")
def DAC_TA(ma_bang, ten, tac_nhan, tien, chinh, ngoai_le, hau):
    BANG(ma_bang, ["Mục", "Nội dung"], [
        (("Tên use case"), ten), (("Tác nhân"), tac_nhan), (("Tiền điều kiện"), tien),
        (("Luồng chính"), chinh), (("Luồng ngoại lệ"), ngoai_le), (("Hậu điều kiện"), hau)], [3.3, 12.2])

DAC_TA("Bảng 3.3. Đặc tả use case Đăng nhập", "Đăng nhập", "Nhân viên (mọi vai trò)",
       "Nhân viên đã có tài khoản đang hoạt động.",
       "1. Nhân viên nhập tên đăng nhập, mật khẩu. 2. Hệ thống kiểm tra mật khẩu với bản băm BCrypt. "
       "3. Hệ thống tạo token phiên (hiệu lực 8 giờ, gia hạn khi còn dùng). 4. Giao diện lưu token, hiển thị menu theo vai trò.",
       "Sai tên đăng nhập hoặc mật khẩu: báo lỗi, không cấp token. Tài khoản bị khóa: báo “Tài khoản đã bị khóa”.",
       "Nhân viên vào được các màn hình đúng quyền; API khác vai trò trả lỗi 403.")
DAC_TA("Bảng 3.4. Đặc tả use case Gọi món", "Gọi món", "Phục vụ, Quản lý",
       "Đã đăng nhập; bàn đã được mở (có hóa đơn đang phục vụ).",
       "1. Chọn bàn trên sơ đồ. 2. Chọn món đang bán, nhập số lượng, ghi chú. 3. Bấm “Gọi món”. "
       "4. Hệ thống lưu chi tiết hóa đơn với giá hiện tại, trạng thái bếp “Chờ làm”, cập nhật tạm tính. "
       "5. Món xuất hiện ngay trên màn hình bếp.",
       "Món đã ngừng bán: từ chối. Số lượng ≤ 0 hoặc ghi chú quá 200 ký tự: báo lỗi. Bàn chưa mở: báo lỗi.",
       "Hóa đơn có thêm món; bếp thấy món mới theo thứ tự gọi.")
DAC_TA("Bảng 3.5. Đặc tả use case Thanh toán hóa đơn", "Thanh toán hóa đơn", "Thu ngân, Quản lý",
       "Bàn đang có khách; tất cả món đã ở trạng thái “Đã xong”.",
       "1. Chọn bàn, bấm “Thanh toán”. 2. Hệ thống hiển thị tạm tính. 3. Thu ngân nhập % giảm giá, chọn hình thức "
       "(tiền mặt, chuyển khoản, thẻ, VNPay). 4. Hệ thống tính: tiền giảm, VAT 8% trên số tiền sau giảm, tổng (làm tròn đến đồng). "
       "5. Xác nhận: hóa đơn chuyển “Đã thanh toán”, bàn về “Trống”, in hóa đơn.",
       "Bếp chưa làm xong: chặn thanh toán. Giảm giá > 50%: báo lỗi. Hình thức không hợp lệ: báo lỗi.",
       "Hóa đơn được tính vào báo cáo doanh thu của ngày.")
DAC_TA("Bảng 3.6. Đặc tả use case Thanh toán qua VNPay", "Thanh toán qua VNPay (mở rộng của Thanh toán)", "Thu ngân, Quản lý; Cổng VNPay",
       "Như use case Thanh toán; máy chủ đã cấu hình mã website và khóa bí mật VNPay qua biến môi trường.",
       "1. Thu ngân chọn VNPay. 2. Hệ thống tạo giao dịch, ký HMAC-SHA512, chuyển khách sang trang VNPay. "
       "3. Khách thanh toán. 4. VNPay gọi IPN và chuyển về Return URL. 5. Hệ thống kiểm chữ ký, số tiền, rồi ghi nhận hóa đơn đúng một lần.",
       "Sai chữ ký hoặc sai số tiền: không ghi nhận. Khách hủy: hóa đơn giữ nguyên. Hóa đơn thay đổi sau khi tạo giao dịch: không ghi nhận.",
       "Hóa đơn đã thanh toán, hình thức VNPAY, lưu mã giao dịch và ngân hàng.")

H2("3.5. Quy tắc nghiệp vụ")
BANG("Bảng 3.7. Các quy tắc nghiệp vụ chính", ["Mã", "Quy tắc"], [
    ("QT01", "Tên khu vực không trùng; tên bàn không trùng trong cùng khu vực."),
    ("QT02", "Không xóa bàn đang có khách; không xóa khu vực còn bàn."),
    ("QT03", "Không mở bàn đang có khách; chỉ hủy bàn khi chưa gọi món."),
    ("QT04", "Không gọi món đã ngừng bán; giá món được chốt lúc gọi."),
    ("QT05", "Chỉ xóa món khi bếp chưa bắt đầu làm."),
    ("QT06", "Trạng thái món chỉ đi một chiều: Chờ làm → Đang làm → Đã xong."),
    ("QT07", "Giảm giá tối đa 50%; VAT 8% tính trên số tiền sau giảm; làm tròn đến đồng."),
    ("QT08", "Chỉ thanh toán khi tất cả món đã xong; thanh toán xong bàn trở về trống."),
    ("QT09", "Báo cáo chỉ tính hóa đơn đã thanh toán; ngày không bán vẫn hiện dòng 0 đồng."),
    ("QT10", "Tên món không trùng (không phân biệt hoa thường); món đã từng được gọi thì chỉ ngừng bán, không xóa hẳn."),
    ("QT11", "Quản lý không tự khóa và không tự đổi vai trò của chính mình; khóa hoặc đổi vai trò thì phiên cũ bị hủy."),
    ("QT12", "Giao dịch VNPay chỉ được ghi nhận khi đúng chữ ký, đúng số tiền và chưa ghi nhận trước đó."),
], [1.6, 13.9])

# ---------------- CHUONG 4 ----------------
H1("CHƯƠNG 4. THIẾT KẾ HỆ THỐNG")
H2("4.1. Kiến trúc tổng thể")
P("Hệ thống theo kiến trúc client – server. Frontend React chạy trên trình duyệt, gọi backend qua REST API "
  "trả về JSON. Backend Spring Boot chia ba tầng: Controller nhận yêu cầu và kiểm tra dữ liệu đầu vào, "
  "Service chứa toàn bộ quy tắc nghiệp vụ, Repository truy cập CSDL qua Spring Data JPA. Một interceptor "
  "kiểm tra token và vai trò trước khi yêu cầu tới Controller.")
HINH("sd_kien_truc.png", "Hình 4.1. Kiến trúc tổng thể của hệ thống")
P("Cách chia tầng này giúp: (1) kiểm thử quy tắc nghiệp vụ ở tầng Service mà không cần giao diện; (2) đổi CSDL "
  "từ H2 sang MySQL mà không sửa dòng mã nghiệp vụ nào; (3) frontend và backend phát triển độc lập, chỉ cần "
  "thống nhất định dạng API.")

H2("4.2. Thiết kế cơ sở dữ liệu")
P("CSDL gồm 7 bảng, sinh tự động từ các lớp thực thể JPA. Hóa đơn là bảng trung tâm: mỗi hóa đơn gắn với "
  "một bàn, có nhiều chi tiết, mỗi chi tiết tham chiếu một món. Giao dịch VNPay lưu riêng để đối soát.")
HINH("sd_erd.png", "Hình 4.2. Sơ đồ thực thể liên kết (ERD)")
BANG("Bảng 4.1. Mô tả các bảng", ["Bảng", "Ý nghĩa", "Ràng buộc chính"], [
    ("KhuVuc", "Khu vực trong nhà hàng (Tầng trệt, Sân vườn, Phòng VIP)", "tenKV duy nhất"),
    ("Ban", "Bàn ăn, thuộc một khu vực, có số ghế và trạng thái", "Khóa ngoại tới KhuVuc; trạng thái TRONG/CO_KHACH"),
    ("MonAn", "Món trong thực đơn, giá và cờ còn bán", "Tên món không trùng (kiểm ở Service)"),
    ("NhanVien", "Tài khoản nhân viên, vai trò, trạng thái hoạt động", "tenDangNhap duy nhất; mật khẩu lưu dạng băm"),
    ("HoaDon", "Một lượt phục vụ tại một bàn, từ lúc mở bàn đến lúc thanh toán", "Khóa ngoại tới Ban; các cột tiền kiểu DECIMAL"),
    ("ChiTietHoaDon", "Từng món đã gọi trong hóa đơn, kèm trạng thái bếp", "Khóa ngoại tới HoaDon, MonAn; lưu lại tên và giá lúc gọi"),
    ("GiaoDichVnPay", "Mỗi lần tạo thanh toán VNPay và kết quả trả về", "Mã giao dịch duy nhất; trạng thái chờ/thành công/thất bại"),
], [3.2, 6.8, 5.5])
P("Bảng ChiTietHoaDon cố ý lưu lại tên món và đơn giá tại thời điểm gọi. Nhờ vậy khi quản lý đổi giá hay "
  "ngừng bán món, các hóa đơn cũ và báo cáo doanh thu không bị sai. Các cột tiền dùng kiểu DECIMAL (BigDecimal "
  "trong Java) thay vì số thực để tránh sai số khi cộng tiền.")

H2("4.3. Thiết kế API")
BANG("Bảng 4.2. Các API chính", ["Phương thức – Đường dẫn", "Chức năng", "Vai trò"], [
    ("POST /api/auth/login", "Đăng nhập, trả token", "Mọi người"),
    ("GET /api/auth/me, POST /api/auth/logout", "Thông tin phiên, đăng xuất", "Đã đăng nhập"),
    ("GET/POST/PUT/DELETE /api/khu-vuc, /api/ban", "Quản lý khu vực và bàn", "Quản lý (xem: mọi vai trò)"),
    ("GET /api/mon-an, /api/mon-an/tat-ca; POST/PUT/DELETE /api/mon-an", "Thực đơn", "Quản lý (xem món còn bán: mọi vai trò)"),
    ("GET /api/so-do-ban; POST /api/ban/{maBan}/mo-ban", "Sơ đồ bàn, mở bàn", "Quản lý, Phục vụ, Thu ngân"),
    ("GET /api/hoa-don/{maHD}; POST, DELETE …/mon", "Xem hóa đơn, gọi món, xóa món", "Quản lý, Phục vụ, Thu ngân"),
    ("DELETE /api/hoa-don/{maHD}", "Hủy bàn", "Quản lý, Phục vụ, Thu ngân"),
    ("GET /api/bep/mon-cho; PUT /api/bep/mon/{id}/trang-thai", "Màn hình bếp", "Bếp, Quản lý"),
    ("GET …/tam-tinh; POST …/thanh-toan", "Tạm tính, thanh toán", "Thu ngân, Quản lý"),
    ("POST /api/hoa-don/{maHD}/vnpay; GET /api/vnpay/ket-qua, /ipn", "Thanh toán VNPay", "Thu ngân, Quản lý; VNPay"),
    ("GET /api/bao-cao/doanh-thu", "Báo cáo doanh thu", "Quản lý"),
    ("GET/POST/PUT /api/nhan-vien", "Quản lý nhân viên", "Quản lý"),
    ("POST /api/chatbot", "Hỏi chatbot", "Đã đăng nhập"),
], [6.3, 4.6, 4.6])
P("Phân quyền được khai báo ngay trên Controller bằng chú thích tự viết @YeuCauVaiTro, ví dụ:")
CODE('''@RestController
@RequestMapping("/api/bao-cao")
@YeuCauVaiTro(VaiTro.QUAN_LY)          // chi Quan ly duoc goi
public class BaoCaoController {
    @GetMapping("/doanh-thu")
    public BaoCaoDoanhThu doanhThu(@RequestParam LocalDate tuNgay,
                                   @RequestParam LocalDate denNgay) { ... }
}''')
P("")
P("AuthInterceptor đọc header Authorization: Bearer <token>, tìm phiên đăng nhập; nếu không có phiên thì trả "
  "401, nếu vai trò không nằm trong danh sách cho phép thì trả 403. Lỗi nghiệp vụ được ném bằng ngoại lệ "
  "LoiNghiepVu và được XuLyLoiToanCuc chuyển thành JSON có câu thông báo tiếng Việt để giao diện hiển thị.")

H2("4.4. Sơ đồ tuần tự luồng phục vụ")
P("Sơ đồ dưới đây mô tả luồng chính của hệ thống, từ lúc phục vụ mở bàn tới lúc thu ngân thanh toán.")
HINH("sd_tuan_tu.png", "Hình 4.3. Sơ đồ tuần tự: mở bàn – gọi món – bếp – thanh toán")

H2("4.5. Sơ đồ trạng thái")
P("Hai đối tượng có vòng đời quan trọng nhất là món trong bếp và bàn – hóa đơn. Hệ thống chặn mọi chuyển "
  "trạng thái không có trên sơ đồ, đây cũng là nhóm quy tắc được kiểm thử kỹ nhất.")
HINH("sd_trang_thai.png", "Hình 4.4. Sơ đồ trạng thái của món, bàn và hóa đơn")

H2("4.6. Thiết kế tính tiền")
P("Công thức tính tiền được cài đặt trong ThanhToanService và dùng chung cho cả thanh toán tại quầy lẫn VNPay:")
CODE('''tamTinh  = tong (soLuong x donGia) cua cac mon
tienGiam = tamTinh x giamGia% / 100            (giamGia <= 50)
tienVat  = (tamTinh - tienGiam) x 8 / 100
tongTien = tamTinh - tienGiam + tienVat        (lam tron den dong, HALF_UP)''')
P("")
P("Ví dụ với hóa đơn bàn 5 trong Hình 5.6: tạm tính 230.000 đ, giảm 0%, VAT 8% là 18.400 đ, tổng cộng "
  "248.400 đ.")

H2("4.7. Thiết kế giao diện")
P("Giao diện dùng nền tối, màu nhấn cam, phát triển từ mẫu Mantis (Material UI, giấy phép MIT). Thanh menu dọc bên "
  "trái chia ba nhóm “Tổng quan”, “Nghiệp vụ” và “Quản trị”; thanh trên cùng có chuông thông báo, tên người dùng, vai "
  "trò và nút Đăng xuất; nội dung chính dạng thẻ. Menu chỉ hiện các mục đúng quyền của vai trò đang đăng nhập. Nút chatbot nổi ở góc phải dưới, có mặt ở mọi trang.")
BANG("Bảng 4.3. Các màn hình của hệ thống", ["Màn hình", "Tệp mã nguồn", "Vai trò thấy menu"], [
    ("Đăng nhập", "DangNhap.jsx", "Mọi người"),
    ("Tổng quan", "TongQuan.jsx", "Quản lý"),
    ("Sơ đồ bàn và gọi món", "SoDoBan.jsx", "Quản lý, Phục vụ, Thu ngân"),
    ("Bếp", "ManHinhBep.jsx", "Quản lý, Bếp"),
    ("Thanh toán", "ThanhToan.jsx (hộp thoại)", "Quản lý, Thu ngân"),
    ("Kết quả VNPay", "KetQuaVnPay.jsx", "Thu ngân, Quản lý"),
    ("Báo cáo", "BaoCao.jsx", "Quản lý"),
    ("Quản lý bàn", "QuanLyBan.jsx", "Quản lý"),
    ("Thực đơn", "ThucDon.jsx", "Quản lý"),
    ("Nhân viên", "NhanVien.jsx", "Quản lý"),
    ("Chatbot", "components/Chatbot.jsx", "Mọi người đã đăng nhập"),
], [4.5, 5.5, 5.5])

# ---------------- CHUONG 5 ----------------
H1("CHƯƠNG 5. CÀI ĐẶT VÀ KẾT QUẢ")
H2("5.1. Môi trường cài đặt")
BANG("Bảng 5.1. Môi trường phát triển và chạy thử", ["Thành phần", "Phiên bản / ghi chú"], [
    ("Hệ điều hành", "Windows 11 (máy cá nhân), Ubuntu trong GitHub Codespaces"),
    ("JDK", "Java 21"),
    ("Node.js", "18 trở lên (Codespaces dùng Node 20)"),
    ("Công cụ build", "Maven Wrapper (mvnw), npm"),
    ("CSDL", "H2 trong bộ nhớ (mặc định); MySQL 8 khi chạy với profile mysql"),
    ("Trình duyệt", "Chrome, Edge, Cốc Cốc"),
], [4, 11.5])
P("Chạy trên máy cá nhân chỉ cần hai cửa sổ dòng lệnh:")
CODE('''# Cua so 1 - backend (cong 8080)
cd backend
.\\mvnw.cmd spring-boot:run

# Cua so 2 - frontend (cong 5173)
cd frontend
npm install
npm run dev''')
P("")
P("Sau đó mở trình duyệt vào http://localhost:5173. Vite chuyển tiếp mọi yêu cầu /api sang backend cổng "
  "8080. Ngoài ra có thể mở GitHub Codespaces để chạy toàn bộ hệ thống mà không cần cài gì trên máy.")

H2("5.2. Cấu trúc mã nguồn")
CODE('''nhom10-quan-ly-nha-hang/
|-- backend/                  Spring Boot (Java 21)
|   |-- src/main/java/com/nhom10/nhahang/
|   |   |-- auth/             dang nhap, token, @YeuCauVaiTro
|   |   |-- chatbot/          ChatbotController, ChatbotService
|   |   |-- controller/       11 REST controller
|   |   |-- service/          quy tac nghiep vu
|   |   |-- repository/       Spring Data JPA
|   |   |-- entity/           7 bang + enum trang thai, vai tro
|   |   `-- config/           du lieu mau, cau hinh web
|   `-- src/test/java/        57 ca kiem thu JUnit
|-- frontend/                 React 18 + Vite
|   `-- src/pages/            10 trang giao dien
|-- docs/database/            script tao CSDL MySQL
|-- .devcontainer/            cau hinh GitHub Codespaces
`-- README.md                 huong dan chay tung buoc''')
P("")

H2("5.3. Dữ liệu mẫu")
P("Mặc định hệ thống khởi động với CSDL trống và chỉ tạo tài khoản quanly; Quản lý tự thêm khu vực, bàn, món và "
  "nhân viên. Khi cần demo nhanh, đặt biến môi trường DU_LIEU_MAU=true để nạp sẵn 3 khu vực, 12 bàn, 7 món và 4 tài "
  "khoản ứng với 4 vai trò (Bảng 5.2). Mật khẩu thử nghiệm ghi trong README, chỉ dùng cho môi trường demo.")
BANG("Bảng 5.2. Tài khoản mẫu", ["Tên đăng nhập", "Họ tên", "Vai trò"], [
    ("quanly", "Nguyễn Văn Quản", "Quản lý"), ("thungan", "Trần Thị Thu", "Thu ngân"),
    ("phucvu", "Lê Văn Phục", "Phục vụ"), ("bep", "Phạm Văn Bếp", "Bếp")], [4.5, 6, 5])

H2("5.4. Giao diện và chức năng")
H3("5.4.1. Đăng nhập")
P("Màn hình đăng nhập là trang đầu tiên. Sau khi đăng nhập, hệ thống lưu token và chỉ hiển thị các mục "
  "menu đúng với vai trò của tài khoản; bấm nút “Đăng xuất” ở góc phải trên để thoát.")
HINH("01_dang_nhap.jpg", "Hình 5.1. Màn hình đăng nhập")
H3("5.4.2. Tổng quan")
P("Quản lý đăng nhập sẽ vào trang Tổng quan. Trang gom số liệu 7 ngày gần nhất: doanh thu, số hóa đơn đã thanh "
  "toán, số bàn đang hoạt động, số món đang bán, biểu đồ doanh thu theo ngày, đơn đang mở, món bán chạy và các "
  "lối tắt thao tác nhanh.")
HINH("16_tong_quan.jpg", "Hình 5.2. Trang Tổng quan dành cho Quản lý")
H3("5.4.3. Sơ đồ bàn")
P("Sơ đồ bàn chia theo khu vực. Bàn có khách được tô nền và viền cam, kèm tạm tính và số món đang chờ "
  "bếp; bàn trống giữ nền tối. Menu bên trái của tài khoản Quản lý hiện đủ ba nhóm.")
HINH("02_so_do_ban.jpg", "Hình 5.3. Sơ đồ bàn theo khu vực")
H3("5.4.4. Gọi món")
P("Chọn một bàn có khách, khung bên phải hiện chi tiết hóa đơn: chọn món, số lượng, ghi chú rồi bấm “Gọi món”. "
  "Mỗi món hiện trạng thái bếp; món đang “Chờ làm” có nút Xóa. Tạm tính cập nhật ngay sau mỗi thao tác.")
HINH("03_goi_mon.jpg", "Hình 5.4. Gọi món cho bàn 1, ghi chú “Ít cay”")
H3("5.4.5. Màn hình bếp")
P("Bếp thấy hai cột Chờ làm và Đang làm, món xếp theo giờ gọi, có tên bàn và ghi chú nổi bật. Trang tự làm mới "
  "mỗi 5 giây; món chờ từ 15 phút trở lên được tô màu và gắn nhãn “Trễ”.")
HINH("04_bep.jpg", "Hình 5.5. Màn hình bếp")
H3("5.4.6. Thanh toán")
P("Khi mọi món đã xong, thu ngân bấm “Thanh toán”. Hộp thoại hiển thị hóa đơn chi tiết, tạm tính, giảm giá, "
  "VAT 8% và tổng cộng; thu ngân chọn hình thức rồi xác nhận và in hóa đơn. Nếu bếp chưa làm xong, hệ thống "
  "báo lỗi và không cho thanh toán.")
HINH("06_thanh_toan.jpg", "Hình 5.6. Hộp thoại thanh toán hóa đơn bàn 5")
H3("5.4.7. Thanh toán qua VNPay")
P("Chọn hình thức VNPay, hệ thống tạo giao dịch và chuyển sang cổng VNPay sandbox. Khách nhập thẻ thử nghiệm "
  "của VNPay; kết quả được kiểm chữ ký và số tiền trước khi ghi nhận hóa đơn.")
HINH("15_vnpay_chon.jpg", "Hình 5.7. Chọn thanh toán qua VNPay", 12)
HINH("14_vnpay_sandbox.png", "Hình 5.8. Kết quả thanh toán thử hóa đơn bàn 7 qua VNPay sandbox", 12)
H3("5.4.8. Báo cáo doanh thu")
P("Quản lý chọn khoảng ngày để xem tổng doanh thu, số hóa đơn, trung bình mỗi hóa đơn, biểu đồ doanh thu "
  "theo ngày, bảng chi tiết từng ngày và danh sách món bán chạy.")
HINH("05_bao_cao.jpg", "Hình 5.9. Báo cáo doanh thu")
H3("5.4.9. Quản lý bàn, thực đơn, nhân viên")
P("Các trang quản trị chỉ dành cho Quản lý. Trang Quản lý bàn cho phép thêm, xóa khu vực, thêm, sửa, xóa bàn "
  "và lọc theo khu vực; hệ thống chặn xóa bàn đang có khách.")
HINH("07_quan_ly_ban.jpg", "Hình 5.10. Quản lý khu vực và bàn")
P("Trang Thực đơn cho phép thêm món, sửa giá, tìm và lọc món, gạt công tắc để ngừng bán hoặc bán lại. Món đã từng được gọi thì chỉ chuyển "
  "sang ngừng bán, không xóa hẳn để giữ đúng lịch sử hóa đơn.")
HINH("08_thuc_don.jpg", "Hình 5.11. Quản lý thực đơn")
P("Trang Nhân viên cho phép tạo tài khoản, đổi vai trò, khóa/mở khóa và đặt lại mật khẩu. Tài khoản đang "
  "đăng nhập được đánh dấu “(bạn)” và không có nút Khóa để tránh tự khóa mình.")
HINH("09_nhan_vien.jpg", "Hình 5.12. Quản lý nhân viên", 13)
H3("5.4.10. Chatbot hỗ trợ nhân viên")
P("Chatbot do nhóm tự viết theo luật, hiểu câu hỏi tiếng Việt có dấu hoặc không dấu, trả lời bằng dữ liệu "
  "thật của hệ thống và tôn trọng phân quyền (chỉ Quản lý hỏi được doanh thu). Có các nút gợi ý câu hỏi theo "
  "vai trò; gõ “giúp” để xem bot làm được gì.")
HINH("10_chatbot.jpg", "Hình 5.13. Chatbot trả lời bàn trống, giá món và doanh thu hôm nay", 13)

H2("5.5. Triển khai trên GitHub Codespaces")
P("Thư mục .devcontainer cấu hình một máy ảo có sẵn Java 21, Node 20 và MySQL. Khi tạo Codespace, script tự "
  "cài thư viện, khởi động backend và frontend; người dùng chỉ cần mở cổng 5173. Return URL của VNPay được "
  "tính theo địa chỉ Codespace nên thanh toán thử vẫn quay về đúng trang. Nhờ vậy giảng viên và thành viên "
  "có thể chạy thử sản phẩm chỉ với một trình duyệt.")

# ---------------- CHUONG 6 ----------------
H1("CHƯƠNG 6. KIỂM THỬ")
H2("6.1. Chiến lược kiểm thử")
B([("Kiểm thử đơn vị (tự động): ", "viết bằng JUnit 5 và Spring Boot Test cho tầng Service – nơi chứa quy tắc nghiệp vụ. Mỗi tiêu chí nghiệm thu của story có ít nhất một ca kiểm thử."),
   ("Kiểm thử tích hợp API: ", "gọi thử các API bằng trình duyệt và script, kiểm tra mã trạng thái 200/400/401/403 và thông báo lỗi."),
   ("Kiểm thử hệ thống / nghiệm thu: ", "BA chạy các kịch bản trên giao diện theo đúng vai trò người dùng."),
   ("Kiểm thử build: ", "trước khi gộp Pull Request phải chạy được mvn test và npm run build.")])

H2("6.2. Kết quả kiểm thử tự động")
BANG("Bảng 6.1. Số ca kiểm thử tự động theo module", ["Lớp kiểm thử", "Chức năng", "Số ca"], [
    ("AuthServiceTest", "Đăng nhập, khóa tài khoản, đăng xuất", "4"),
    ("BanServiceTest", "Khu vực và bàn", "5"),
    ("GoiMonServiceTest", "Mở bàn, gọi món, xóa món, hủy bàn", "7"),
    ("BepServiceTest", "Màn hình bếp, trạng thái món", "4"),
    ("ThanhToanServiceTest", "Tính tiền, giảm giá, VAT, chặn thanh toán", "6"),
    ("BaoCaoServiceTest", "Doanh thu, món bán chạy", "3"),
    ("MonAnServiceTest", "Thực đơn", "6"),
    ("NhanVienServiceTest", "Tài khoản, vai trò, khóa", "6"),
    ("VnPayServiceTest", "Chữ ký, URL thanh toán, IPN, chống ghi nhận trùng", "7"),
    ("ChatbotServiceTest", "Hiểu câu hỏi, trả lời theo quyền", "8"),
    ("BackendApplicationTests", "Khởi động ứng dụng", "1"),
    (("Tổng"), "", ("57")),
], [5, 8.5, 2])
P("Lần chạy kiểm thử ngày 21/12/2026 bằng lệnh mvnw test trên nhánh develop: 57/57 ca đạt, 0 lỗi, 0 ca bỏ qua (Tests run: 57, Failures: 0, Errors: 0, Skipped: 0). Các ca kiểm thử chạy trên CSDL H2 trong bộ nhớ nên độc lập với dữ liệu thật.")

H2("6.3. Một số ca kiểm thử tiêu biểu")
BANG("Bảng 6.2. Ca kiểm thử tiêu biểu", ["Mã", "Ca kiểm thử", "Dữ liệu / thao tác", "Kết quả mong đợi", "KQ"], [
    ("TC01", "Đăng nhập đúng", "quanly / mật khẩu mẫu", "Nhận token, vai trò QUAN_LY", "Đạt"),
    ("TC02", "Đăng nhập sai mật khẩu", "quanly / sai", "Báo lỗi, không có token", "Đạt"),
    ("TC03", "Tài khoản bị khóa", "Khóa phucvu rồi đăng nhập", "Không đăng nhập được, phiên cũ bị hủy", "Đạt"),
    ("TC04", "Mở bàn đang có khách", "Mở bàn 1 hai lần", "Lần 2 báo lỗi", "Đạt"),
    ("TC05", "Gọi món ngừng bán", "Gọi “Lẩu thái” (ngừng bán)", "Báo lỗi, không thêm món", "Đạt"),
    ("TC06", "Xóa món bếp đang làm", "Xóa món trạng thái DANG_LAM", "Báo lỗi", "Đạt"),
    ("TC07", "Bếp chuyển ngược trạng thái", "DA_XONG → DANG_LAM", "Báo lỗi", "Đạt"),
    ("TC08", "Tính tiền có giảm giá", "Tạm tính 230.000, giảm 10%", "Giảm 23.000; VAT 16.560; tổng 223.560", "Đạt"),
    ("TC09", "Giảm giá quá giới hạn", "Giảm 60%", "Báo lỗi “tối đa 50%”", "Đạt"),
    ("TC10", "Thanh toán khi bếp chưa xong", "Bàn còn món CHO_LAM", "Chặn thanh toán", "Đạt"),
    ("TC11", "VNPay sai chữ ký", "Sửa tham số trả về", "Không ghi nhận hóa đơn", "Đạt"),
    ("TC12", "VNPay gọi IPN hai lần", "Gửi lại cùng kết quả", "Chỉ ghi nhận một lần", "Đạt"),
    ("TC13", "Phân quyền API", "Phục vụ gọi /api/bao-cao", "Trả 403", "Đạt"),
], [1.3, 3.4, 3.9, 5.2, 1.7])

H2("6.4. Lỗi phát hiện và xử lý")
BANG("Bảng 6.3. Các lỗi đã ghi nhận trên Jira", ["Issue", "Mô tả lỗi", "Nguyên nhân", "Cách xử lý"], [
    ("KAN-43", "Ghi chú dài làm tràn ô trong bảng gọi món", "Bố cục bảng mới sau khi đổi giao diện", "Cho phép xuống dòng trong ô ghi chú"),
    ("KAN-44", "Chữ trên nút bị viết hoa toàn bộ", "Mặc định của Material UI", "Đặt textTransform: none cho nút trong theme"),
    ("KAN-45", "Codespaces báo lỗi 502 khi mở cổng 5173", "Mạng VPN trên máy người dùng chặn cổng chuyển tiếp của Codespaces", "Tắt VPN khi chạy thử; ghi vào mục Xử lý lỗi thường gặp của README"),
], [1.8, 4.5, 4.6, 4.6])

# ---------------- CHUONG 7 ----------------
H1("CHƯƠNG 7. KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN")
H2("7.1. Kết quả đạt được")
B(["Hoàn thành phần mềm quản lý nhà hàng chạy được, phủ đủ luồng nghiệp vụ: mở bàn – gọi món – bếp – thanh toán – báo cáo.",
   "Phân quyền rõ ràng cho 4 vai trò, mật khẩu băm BCrypt, mọi API đều được kiểm tra token và vai trò.",
   "Tích hợp thanh toán trực tuyến VNPay sandbox có kiểm chữ ký, kiểm số tiền và chống ghi nhận trùng.",
   "Chatbot tự viết hỗ trợ nhân viên, không phụ thuộc dịch vụ AI trả phí.",
   "57 ca kiểm thử tự động cho các quy tắc nghiệp vụ; README hướng dẫn chạy từng bước; chạy được trên Codespaces.",
   "Áp dụng Scrum thực tế: 6 Epic, 36 issue, 3 sprint có story point; hơn 25 Pull Request đã gộp trên GitHub."])

H2("7.2. Hạn chế")
B(["Phiên đăng nhập lưu trong bộ nhớ máy chủ, khởi động lại backend thì người dùng phải đăng nhập lại; chưa hỗ trợ chạy nhiều máy chủ.",
   "Màn hình bếp cập nhật bằng cách hỏi lại máy chủ mỗi 5 giây thay vì đẩy dữ liệu thời gian thực.",
   "Chưa có kiểm thử tự động cho giao diện (end-to-end) và kiểm thử tải.",
   "VNPay mới dùng môi trường sandbox; chưa có chức năng hoàn tiền.",
   "Chưa quản lý kho nguyên liệu, đặt bàn trước và khách hàng thân thiết."])

H2("7.3. Hướng phát triển")
B(["Dùng WebSocket để màn hình bếp và sơ đồ bàn cập nhật tức thời.",
   "Lưu phiên bằng JWT hoặc Redis để chạy được nhiều máy chủ.",
   "Thêm đặt bàn trực tuyến, gọi món bằng mã QR tại bàn, tích điểm khách hàng.",
   "Quản lý kho: định lượng nguyên liệu theo món, cảnh báo sắp hết.",
   "Viết kiểm thử giao diện tự động và thiết lập CI chạy kiểm thử trên mỗi Pull Request.",
   "Triển khai lên máy chủ thật (Docker) với tên miền và HTTPS."])

H2("7.4. Bài học kinh nghiệm")
P("Về kỹ thuật, nhóm học được cách chia tầng một ứng dụng Spring Boot, cách giữ quy tắc nghiệp vụ ở một chỗ để "
  "dễ kiểm thử, cách xử lý tiền bằng BigDecimal, và cách tích hợp một cổng thanh toán có ký số.")
P("Về quản lý dự án, nhóm thấy rõ giá trị của việc chia nhỏ công việc: mỗi story nhỏ, có tiêu chí nghiệm thu "
  "và kiểm thử đi kèm giúp phát hiện lỗi sớm. Việc gắn mã issue vào nhánh, commit và Pull Request giúp truy "
  "vết từ yêu cầu tới dòng mã. Ngoài ra, viết tài liệu hướng dẫn chạy ngay khi phát triển (thay vì để cuối kỳ) "
  "giúp các thành viên tự chạy được dự án và giảm phụ thuộc vào một người.")

# ---------------- TAI LIEU THAM KHAO ----------------
p = doc.add_heading("TÀI LIỆU THAM KHẢO", 1)
for i, t in enumerate([
    "Ian Sommerville, Software Engineering, 10th Edition, Pearson, 2015.",
    "Ken Schwaber, Jeff Sutherland, The Scrum Guide, 2020. https://scrumguides.org",
    "Spring Boot Reference Documentation. https://docs.spring.io/spring-boot/",
    "React Documentation. https://react.dev",
    "Material UI Documentation. https://mui.com/material-ui/",
    "VNPay, Tài liệu tích hợp cổng thanh toán VNPay (môi trường sandbox). https://sandbox.vnpayment.vn/apis/",
    "Atlassian, Jira Software Documentation. https://support.atlassian.com/jira-software-cloud/",
    "GitHub Docs – About pull requests; GitHub Codespaces. https://docs.github.com",
], 1):
    q = doc.add_paragraph(f"[{i}] {t}"); q.paragraph_format.first_line_indent = Cm(0)

# ---------------- PHU LUC ----------------
h = doc.add_heading("PHỤ LỤC. HƯỚNG DẪN CHẠY NHANH", 1); h.paragraph_format.page_break_before = False; h.paragraph_format.space_before = Pt(24)
P("Mã nguồn: https://github.com/ThuanTOM/nhom10-quan-ly-nha-hang (chi tiết đầy đủ trong README.md).")
B([("Cách 1 – Codespaces: ", "mở repo trên GitHub → Code → Codespaces → Create codespace on main → chờ 3–5 phút → mở cổng 5173."),
   ("Cách 2 – Máy cá nhân: ", "cài Java 21, Node.js 18+, Git; clone repo; chạy backend bằng .\\mvnw.cmd spring-boot:run và frontend bằng npm install, npm run dev; mở http://localhost:5173."),
   ("Cách 3 – MySQL: ", "chạy script docs/database/tao_csdl_mysql.sql, đặt biến môi trường kết nối rồi chạy backend với profile mysql."),
   ("Kiểm thử: ", "cd backend → .\\mvnw.cmd test; cd frontend → npm run build.")])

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
