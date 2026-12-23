# -*- coding: utf-8 -*-
# Sinh file thuyet trinh do an CNPM Nhom 10 (python-pptx, 16:9).
import os, sys
from PIL import Image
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
        r = p.add_run(); r.text = "▪  "; r.font.color.rgb = XANH; r.font.size = Pt(size); r.font.name = FONT
        if head:
            r = p.add_run(); r.text = head; r.font.bold = True; r.font.size = Pt(size); r.font.color.rgb = DAM; r.font.name = FONT
        r = p.add_run(); r.text = body; r.font.size = Pt(size); r.font.color.rgb = DAM; r.font.name = FONT
    return tb

def hop(slide, x, y, w, h, fill=NHAT, line=None):
    s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    s.adjustments[0] = 0.06
    s.fill.solid(); s.fill.fore_color.rgb = fill
    if line: s.line.color.rgb = line; s.line.width = Pt(1)
    else: s.line.fill.background()
    s.shadow.inherit = False
    return s

def anh(slide, file, x, y, w, h, vien=True):
    path = os.path.join(ANH, file)
    iw, ih = Image.open(path).size
    k = min(w / iw, h / ih)
    nw, nh = int(iw * k), int(ih * k)
    pic = slide.shapes.add_picture(path, x + (w - nw) // 2, y + (h - nh) // 2, nw, nh)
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
                    run.font.bold = (r == 0); run.font.color.rgb = TRANG if r == 0 else DAM
            cell.fill.solid(); cell.fill.fore_color.rgb = XANH if r == 0 else (NHAT if r % 2 == 0 else TRANG)
    return t

# ---------- 1. Bia ----------
s = prs.slides.add_slide(BLANK); so_trang[0] += 1
nen = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H); nen.fill.solid(); nen.fill.fore_color.rgb = XANH; nen.line.fill.background()
chu(s, Cm(2), Cm(1.5), Cm(30), Cm(1), "TRƯỜNG ĐẠI HỌC CÔNG NGHỆ TP. HCM (HUTECH) – KHOA CÔNG NGHỆ THÔNG TIN", 14, True, TRANG)
chu(s, Cm(2), Cm(2.4), Cm(30), Cm(1), "Đồ án học phần Công nghệ phần mềm", 16, False, TRANG)
chu(s, Cm(2), Cm(5.2), Cm(30), Cm(2.5), "PHẦN MỀM QUẢN LÝ NHÀ HÀNG", 46, True, TRANG)
chu(s, Cm(2), Cm(7.9), Cm(30), Cm(1.2), "Java Spring Boot + React  •  Quản lý dự án theo Scrum trên Jira", 20, False, TRANG)
chu(s, Cm(2), Cm(11), Cm(30), Cm(4), [
    "Nhóm 10",
    "Lương Trí Thuần – 2410060364 (PM)",
    "Trương Thế Tài – 2410060393 (DEV)",
    "Trần Vũ Luân – 2410060399 (BA)",
    "GVHD: Nguyễn Hữu Trung"], 17, False, TRANG)
chu(s, Cm(2), H - Cm(1.8), Cm(30), Cm(1), "TP. Hồ Chí Minh, 12/2026", 13, False, TRANG)
s.notes_slide.notes_text_frame.text = "Chào thầy/cô, nhóm 10 trình bày đồ án Phần mềm quản lý nhà hàng. Giới thiệu thành viên và vai trò."

# ---------- 2. Noi dung ----------
s = slide_moi("Nội dung trình bày")
muc = ["Bài toán và mục tiêu", "Tổ chức và quản lý dự án (Scrum, Jira, GitHub)", "Phân tích yêu cầu",
       "Thiết kế hệ thống", "Demo sản phẩm", "Kiểm thử", "Kết luận và hướng phát triển"]
for i, m in enumerate(muc):
    y = Cm(3.6) + i * Cm(1.95)
    o = hop(s, Cm(3), y, Cm(1.5), Cm(1.5), XANH)
    o.text_frame.text = str(i + 1)
    p = o.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    p.runs[0].font.size = Pt(20); p.runs[0].font.bold = True; p.runs[0].font.color.rgb = TRANG; p.runs[0].font.name = FONT
    chu(s, Cm(5.2), y, Cm(24), Cm(1.5), m, 22, False, DAM, anchor=MSO_ANCHOR.MIDDLE)

# ---------- 3. Bai toan ----------
s = slide_moi("Bài toán và mục tiêu", "Số hóa quy trình phục vụ tại chỗ của nhà hàng vừa và nhỏ",
              "Nêu vấn đề: giấy ghi món, phiếu bếp viết tay, cộng tiền tay, không có báo cáo. Mục tiêu: một ứng dụng web chung cho 4 vai trò.")
hop(s, Cm(1.5), Cm(3.8), Cm(14.8), Cm(13.4), RGBColor(0xFE, 0xF2, 0xF2))
chu(s, Cm(2.2), Cm(4.2), Cm(13), Cm(1), "Hiện trạng", 22, True, RGBColor(0xB9, 0x1C, 0x1C))
gach(s, Cm(2.2), Cm(5.6), Cm(13.6), Cm(11), [
    "Phục vụ ghi món bằng giấy, dễ sai, dễ thất lạc",
    "Bếp không biết món nào gọi trước, món nào chờ lâu",
    "Thu ngân cộng tiền tay, tính giảm giá – VAT dễ nhầm",
    "Chủ nhà hàng không biết doanh thu, món bán chạy nếu không ngồi cộng sổ"], 18)
hop(s, Cm(17.3), Cm(3.8), Cm(15), Cm(13.4), NHAT)
chu(s, Cm(18), Cm(4.2), Cm(13), Cm(1), "Mục tiêu", 22, True, XANH)
gach(s, Cm(18), Cm(5.6), Cm(13.8), Cm(11), [
    "Sơ đồ bàn trực quan, gọi món trên máy tính bảng",
    "Màn hình bếp theo thứ tự gọi, cảnh báo món chờ > 15 phút",
    "Tính tiền tự động: giảm giá ≤ 50%, VAT 8%, thanh toán VNPay",
    "Báo cáo doanh thu, món bán chạy; chatbot hỗ trợ nhân viên",
    "Áp dụng đầy đủ Scrum: backlog, sprint, story point, PR review"], 18)

# ---------- 4. Doi tuong ----------
s = slide_moi("Người dùng và phạm vi", "4 vai trò, phân quyền đến từng API",
              "Mỗi vai trò chỉ thấy menu và gọi được API đúng quyền. Ngoài phạm vi: giao hàng, đặt bàn online, kho, chấm công.")
vt = [("Phục vụ", "Sơ đồ bàn, mở bàn, gọi món + ghi chú, xóa món chưa làm, hủy bàn chưa gọi món"),
      ("Bếp", "Danh sách món chờ theo thứ tự gọi, Bắt đầu làm → Xong, tự làm mới 5 giây"),
      ("Thu ngân", "Tạm tính, giảm giá, VAT, chọn hình thức thanh toán, VNPay, in hóa đơn"),
      ("Quản lý", "Toàn quyền: báo cáo doanh thu, quản lý bàn, thực đơn, nhân viên")]
for i, (a, b) in enumerate(vt):
    x = Cm(1.5) + i * Cm(7.8)
    hop(s, x, Cm(3.9), Cm(7.3), Cm(8.2), NHAT)
    chu(s, x + Cm(0.5), Cm(4.3), Cm(6.3), Cm(1.2), a, 22, True, XANH)
    chu(s, x + Cm(0.5), Cm(5.8), Cm(6.3), Cm(6), b, 16, False, DAM)
chu(s, Cm(1.5), Cm(12.9), Cm(31), Cm(1), "Ngoài phạm vi (hướng phát triển):", 16, True, DAM)
chu(s, Cm(1.5), Cm(13.9), Cm(31), Cm(2), "Đặt bàn trực tuyến • Giao hàng • Quản lý kho nguyên liệu • Chấm công, tính lương • Tích điểm khách hàng", 16, False, XAM)

# ---------- 5. Cong nghe ----------
s = slide_moi("Công nghệ sử dụng", ghi_chu="Backend Spring Boot chia 3 tầng; H2 để demo không cần cài, MySQL để lưu lâu dài; Codespaces để chạy thử trên trình duyệt.")
cn = [("Backend", "Java 21 • Spring Boot 4.1\nWeb MVC • Data JPA • Validation"),
      ("Frontend", "React 18 • Vite 4.5\nMaterial UI 9"),
      ("Cơ sở dữ liệu", "H2 trong bộ nhớ (mặc định)\nMySQL 8 (profile mysql)"),
      ("Bảo mật – Thanh toán", "BCrypt • Token phiên 8 giờ\nVNPay sandbox (HMAC-SHA512)"),
      ("Kiểm thử", "JUnit 5 • Spring Boot Test\n57 ca kiểm thử tự động"),
      ("Quản lý – Triển khai", "Jira (Scrum) • GitHub PR\nGitHub Codespaces")]
for i, (a, b) in enumerate(cn):
    x = Cm(1.5) + (i % 3) * Cm(10.5); y = Cm(3.4) + (i // 3) * Cm(6.9)
    hop(s, x, y, Cm(9.9), Cm(6.2), NHAT)
    chu(s, x + Cm(0.6), y + Cm(0.5), Cm(8.8), Cm(1.2), a, 20, True, XANH)
    chu(s, x + Cm(0.6), y + Cm(2.0), Cm(8.8), Cm(4), b.split("\n"), 17, False, DAM)

# ---------- 6. To chuc nhom + sprint ----------
s = slide_moi("Quản lý dự án theo Scrum", "6 Epic • 36 issue • 3 sprint • 134 story point",
              "PM kiêm Scrum Master/PO, DEV lập trình và viết test, BA viết user story, use case, test case. Velocity S1 55 điểm/3 tuần, S2 47 điểm/1 tuần.")
bang(s, Cm(1.5), Cm(3.7), Cm(31), [
    ["Sprint", "Thời gian", "Mục tiêu", "Việc", "SP", "Trạng thái"],
    ["Sprint 1", "19/11 – 09/12", "Đăng nhập, danh mục, gọi món – bếp, thanh toán, báo cáo", "12", "55", "Hoàn thành"],
    ["Sprint 2", "10/12 – 17/12", "Chatbot, VNPay, MySQL, Codespaces, giao diện Mantis, sửa 3 lỗi", "12", "47", "Hoàn thành"],
    ["Sprint 3", "18/12 – 31/12", "Use case, ERD, test case, nghiệm thu, demo, báo cáo", "12", "32", "Đang chạy"],
], [3.2, 4.2, 15.2, 2, 2, 4.4], 15, Cm(1.3))
bang(s, Cm(1.5), Cm(10.2), Cm(31), [
    ["Thành viên", "Vai trò", "Trách nhiệm chính"],
    ["Lương Trí Thuần", "PM (Scrum Master, PO)", "Kế hoạch, chia sprint, Jira, review – gộp PR, phát hành, báo cáo"],
    ["Trương Thế Tài", "DEV", "Backend, frontend, kiểm thử tự động, Codespaces, MySQL"],
    ["Trần Vũ Luân", "BA", "User story, tiêu chí nghiệm thu, use case, ERD, test case"],
], [5.5, 6.5, 19], 15, Cm(1.2))

# ---------- 7. Jira ----------
s = slide_moi("Theo dõi tiến độ trên Jira", "Timeline Epic – Sprint và Backlog có story point")
anh(s, "12_jira_timeline.jpg", Cm(1.5), Cm(3.5), Cm(15.3), Cm(13.6))
anh(s, "13_jira_backlog.jpg", Cm(17.2), Cm(3.5), Cm(15.3), Cm(13.6))

# ---------- 8. Git ----------
s = slide_moi("Quy trình quản lý mã nguồn", "feature/KAN-xx → develop → main, mọi thay đổi đi qua Pull Request",
              "Tên nhánh, commit, PR đều mang mã issue để Jira tự liên kết. Hơn 25 PR đã gộp, không commit thẳng lên main.")
anh(s, "sd_quy_trinh_git.png", Cm(1.5), Cm(3.4), Cm(31), Cm(6.2), False)
anh(s, "11_github_pr.jpg", Cm(6), Cm(9.8), Cm(22), Cm(7.6))

# ---------- 9. Use case ----------
s = slide_moi("Phân tích yêu cầu – Use case", "11 yêu cầu chức năng, 12 quy tắc nghiệp vụ",
              "Tác nhân tổng quát Nhân viên dùng chung Đăng nhập và Chatbot. VNPay là extend của Thanh toán.")
anh(s, "sd_use_case.png", Cm(1.5), Cm(3.4), Cm(19), Cm(14), False)
hop(s, Cm(21.3), Cm(3.6), Cm(11.2), Cm(13.6), NHAT)
chu(s, Cm(21.9), Cm(3.9), Cm(10), Cm(1), "Quy tắc nghiệp vụ chính", 18, True, XANH)
gach(s, Cm(21.9), Cm(5.2), Cm(10.3), Cm(12), [
    "Giá món chốt lúc gọi",
    "Chỉ xóa món khi bếp chưa làm",
    "Trạng thái món đi một chiều",
    "Giảm giá ≤ 50%, VAT 8% sau giảm, làm tròn đến đồng",
    "Chỉ thanh toán khi bếp xong hết",
    "Không xóa bàn đang có khách",
    "VNPay: đúng chữ ký, đúng tiền, ghi nhận một lần"], 15, 5)

# ---------- 10. Kien truc ----------
s = slide_moi("Kiến trúc hệ thống", "Client – server, backend 3 tầng Controller – Service – Repository",
              "Quy tắc nghiệp vụ nằm hết ở Service nên test được không cần giao diện; đổi H2 sang MySQL không sửa mã nghiệp vụ.")
anh(s, "sd_kien_truc.png", Cm(1.5), Cm(3.4), Cm(31), Cm(14), False)

# ---------- 11. ERD ----------
s = slide_moi("Thiết kế cơ sở dữ liệu", "7 bảng – Hóa đơn là bảng trung tâm",
              "ChiTietHoaDon lưu lại tên và giá lúc gọi để đổi giá không làm sai hóa đơn cũ. Tiền dùng DECIMAL/BigDecimal.")
anh(s, "sd_erd.png", Cm(1.5), Cm(3.4), Cm(31), Cm(14), False)

# ---------- 12. Tuan tu ----------
s = slide_moi("Luồng nghiệp vụ chính", "Mở bàn → gọi món → bếp → thanh toán",
              "Đi qua 12 bước trên sơ đồ tuần tự; đây cũng là kịch bản demo.")
anh(s, "sd_tuan_tu.png", Cm(1.5), Cm(3.4), Cm(31), Cm(14), False)

# ---------- 13-17. Demo ----------
def demo(tieu_de, phu, a1, c1, a2, c2, ghi):
    s = slide_moi(tieu_de, phu, ghi)
    anh(s, a1, Cm(1.5), Cm(3.5), Cm(15.3), Cm(12.4)); chu(s, Cm(1.5), Cm(16.1), Cm(15.3), Cm(0.9), c1, 14, False, XAM, PP_ALIGN.CENTER)
    anh(s, a2, Cm(17.2), Cm(3.5), Cm(15.3), Cm(12.4)); chu(s, Cm(17.2), Cm(16.1), Cm(15.3), Cm(0.9), c2, 14, False, XAM, PP_ALIGN.CENTER)
demo("Demo – Đăng nhập và Tổng quan", "Giao diện nền tối, màu nhấn cam; menu hiện theo vai trò",
     "01_dang_nhap.jpg", "Màn hình đăng nhập", "16_tong_quan.jpg", "Tổng quan 7 ngày dành cho Quản lý",
     "Đăng nhập quanly. Tổng quan gom doanh thu, hóa đơn, bàn đang hoạt động, món đang bán và lối tắt thao tác.")
demo("Demo – Sơ đồ bàn và gọi món", "Bàn có khách tô cam, kèm tạm tính và số món chờ bếp",
     "02_so_do_ban.jpg", "Sơ đồ bàn theo khu vực", "03_goi_mon.jpg", "Gọi món kèm ghi chú “Ít cay”",
     "Đăng nhập phucvu, mở bàn, gọi món. Món mới hiện ngay trên màn hình bếp.")
demo("Demo – Bếp và thanh toán", "Bếp làm theo thứ tự gọi; thanh toán chỉ mở khi bếp xong hết",
     "04_bep.jpg", "Màn hình bếp: Chờ làm / Đang làm", "06_thanh_toan.jpg", "Bàn 5: 230.000 + VAT 18.400 = 248.400 đ",
     "Bếp bấm Bắt đầu làm rồi Xong. Thu ngân nhập giảm giá, chọn hình thức, in hóa đơn.")
demo("Demo – VNPay và báo cáo doanh thu", "VNPay sandbox có kiểm chữ ký HMAC-SHA512 và số tiền",
     "15_vnpay_chon.jpg", "Thanh toán qua VNPay", "05_bao_cao.jpg", "Báo cáo doanh thu theo ngày, món bán chạy",
     "VNPay gọi IPN và Return URL; hệ thống chỉ ghi nhận một lần. Quản lý xem báo cáo theo khoảng ngày.")
demo("Demo – Quản trị và chatbot", "Quản lý bàn, thực đơn, nhân viên; chatbot trả lời bằng dữ liệu thật",
     "09_nhan_vien.jpg", "Quản lý nhân viên, khóa tài khoản", "10_chatbot.jpg", "Chatbot: bàn trống, giá món, doanh thu",
     "Chatbot viết theo luật, hiểu tiếng Việt có dấu/không dấu, tôn trọng phân quyền (chỉ Quản lý hỏi doanh thu).")

# ---------- 17. Kiem thu ----------
s = slide_moi("Kiểm thử", "JUnit 5 cho tầng Service – mỗi tiêu chí nghiệm thu có ít nhất một ca test",
              "Kết quả chạy mvnw test ngày 21/12/2026: 57/57 đạt. Ngoài ra BA kiểm thử nghiệm thu trên giao diện.")
hop(s, Cm(1.5), Cm(3.6), Cm(9), Cm(6.4), XANH)
chu(s, Cm(1.5), Cm(4.0), Cm(9), Cm(3), "57 / 57", 54, True, TRANG, PP_ALIGN.CENTER)
chu(s, Cm(1.5), Cm(7.6), Cm(9), Cm(2), ["ca kiểm thử tự động đạt", "0 lỗi • 0 bỏ qua"], 16, False, TRANG, PP_ALIGN.CENTER)
bang(s, Cm(11.5), Cm(3.6), Cm(21), [
    ["Lớp kiểm thử", "Số ca", "Lớp kiểm thử", "Số ca"],
    ["ChatbotService", "8", "MonAnService", "6"],
    ["GoiMonService", "7", "NhanVienService", "6"],
    ["VnPayService", "7", "BanService", "5"],
    ["ThanhToanService", "6", "AuthService / BepService", "4 / 4"],
    ["BaoCaoService", "3", "Khởi động ứng dụng", "1"],
], [6.5, 2.5, 9.5, 2.5], 14, Cm(1.05))
chu(s, Cm(1.5), Cm(10.8), Cm(31), Cm(1), "Lỗi phát hiện sau khi đổi giao diện (Sprint 2) – đã sửa", 18, True, DAM)
bang(s, Cm(1.5), Cm(11.9), Cm(31), [
    ["Issue", "Lỗi", "Cách xử lý"],
    ["KAN-43", "Ghi chú dài tràn ô bảng gọi món", "Cho phép xuống dòng trong ô ghi chú"],
    ["KAN-44", "Chữ trên nút bị viết hoa toàn bộ", "textTransform: none trong theme"],
    ["KAN-45", "Codespaces báo 502 khi mở cổng 5173", "Do VPN chặn cổng chuyển tiếp – ghi vào README"],
], [3, 13, 15], 14, Cm(1.0))

# ---------- 18. Ket luan ----------
s = slide_moi("Kết luận và hướng phát triển")
cot = [("Đạt được", XANH, ["Phủ đủ luồng mở bàn → báo cáo", "Phân quyền 4 vai trò, BCrypt", "VNPay sandbox an toàn",
                           "Chatbot tự viết, không tốn phí", "57 test, README, Codespaces", "Scrum thật: 3 sprint, hơn 25 PR"]),
       ("Hạn chế", RGBColor(0xB9, 0x1C, 0x1C), ["Phiên lưu trong bộ nhớ", "Bếp làm mới 5 giây, chưa realtime",
                                                 "Chưa test giao diện tự động", "VNPay mới ở sandbox"]),
       ("Hướng phát triển", RGBColor(0x05, 0x96, 0x69), ["WebSocket cho bếp và sơ đồ bàn", "JWT / Redis cho phiên",
                                                          "Gọi món bằng QR, đặt bàn online", "Quản lý kho nguyên liệu", "CI chạy test mỗi PR, Docker + HTTPS"])]
for i, (t, mau, ds) in enumerate(cot):
    x = Cm(1.5) + i * Cm(10.5)
    hop(s, x, Cm(3.4), Cm(9.9), Cm(13.8), NHAT)
    chu(s, x + Cm(0.6), Cm(3.8), Cm(8.8), Cm(1.2), t, 22, True, mau)
    gach(s, x + Cm(0.6), Cm(5.4), Cm(9), Cm(11.5), ds, 16, 7)

# ---------- 19. Cam on ----------
s = prs.slides.add_slide(BLANK); so_trang[0] += 1
nen = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, W, H); nen.fill.solid(); nen.fill.fore_color.rgb = XANH; nen.line.fill.background()
chu(s, Cm(2), Cm(6), Cm(30), Cm(3), "CẢM ƠN THẦY/CÔ ĐÃ LẮNG NGHE", 44, True, TRANG, PP_ALIGN.CENTER)
chu(s, Cm(2), Cm(9.3), Cm(30), Cm(1.5), "Hỏi – đáp", 26, False, TRANG, PP_ALIGN.CENTER)
chu(s, Cm(2), Cm(13), Cm(30), Cm(1.2), "Mã nguồn: github.com/ThuanTOM/nhom10-quan-ly-nha-hang", 18, False, TRANG, PP_ALIGN.CENTER)

prs.core_properties.title = "Nhóm 10 – Phần mềm quản lý nhà hàng"
prs.core_properties.author = "Nhóm 10"
prs.save(OUT)
print("Da luu", OUT, "so slide", len(prs.slides))
