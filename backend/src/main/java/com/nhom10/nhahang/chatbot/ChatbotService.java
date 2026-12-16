package com.nhom10.nhahang.chatbot;

import java.math.BigDecimal;
import java.text.Normalizer;
import java.text.NumberFormat;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.Comparator;
import java.util.List;
import java.util.Locale;
import java.util.Optional;
import java.util.stream.Collectors;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.auth.PhienDangNhap;
import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.ChiTietHoaDon;
import com.nhom10.nhahang.entity.MonAn;
import com.nhom10.nhahang.entity.TrangThaiBep;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.service.BaoCaoService;
import com.nhom10.nhahang.service.BepService;
import com.nhom10.nhahang.service.GoiMonService;
import com.nhom10.nhahang.service.GoiMonService.BanTrenSoDo;
import com.nhom10.nhahang.service.MonAnService;

/**
 * KAN-21, KAN-24: chatbot ho tro nhan vien do nhom tu viet, khong dung AI ben ngoai.
 * Nhan dien y dinh tu cau hoi tieng Viet (co dau hoac khong dau) bang tu khoa
 * va tra loi bang du lieu that cua he thong, loc theo vai tro nguoi hoi.
 */
@Service
@Transactional(readOnly = true)
public class ChatbotService {

    static final int DO_DAI_TOI_DA = 300;

    static final String GOI_Y = """
            Em có thể trả lời các câu như:
            • "Thực đơn hôm nay có gì?"
            • "Phở bò giá bao nhiêu?"
            • "Còn bàn trống không?"
            • "Bếp còn bao nhiêu món chờ?"
            • "Doanh thu hôm nay?" (chỉ Quản lý)
            • "Cách gọi món?", "Cách thanh toán?", "Món nào rẻ nhất?"
            • "Mấy giờ mở cửa?", "Thanh toán bằng gì?", "VAT bao nhiêu?"
            Gõ "giúp" để xem lại hướng dẫn.""";

    private final MonAnService monAnService;
    private final GoiMonService goiMonService;
    private final BepService bepService;
    private final BaoCaoService baoCaoService;
    private final String gioMoCua;
    private final int vatPhanTram;

    public ChatbotService(MonAnService monAnService, GoiMonService goiMonService, BepService bepService,
            BaoCaoService baoCaoService,
            @Value("${nhahang.gio-mo-cua:9:00 - 22:00 hằng ngày}") String gioMoCua,
            @Value("${nhahang.vat-phan-tram:8}") int vatPhanTram) {
        this.gioMoCua = gioMoCua;
        this.vatPhanTram = vatPhanTram;
        this.monAnService = monAnService;
        this.goiMonService = goiMonService;
        this.bepService = bepService;
        this.baoCaoService = baoCaoService;
    }

    public TraLoi traLoi(String cauHoi, PhienDangNhap phien) {
        String cau = cauHoi == null ? "" : cauHoi.trim();
        if (cau.isEmpty()) {
            throw LoiNghiepVu.khongHopLe("Vui lòng nhập câu hỏi");
        }
        if (cau.length() > DO_DAI_TOI_DA) {
            throw LoiNghiepVu.khongHopLe("Câu hỏi tối đa " + DO_DAI_TOI_DA + " ký tự");
        }
        return new TraLoi(traLoiBot(cau, phien.vaiTro()));
    }

    String traLoiBot(String cauHoi, VaiTro vaiTro) {
        String q = boDau(cauHoi);
        List<MonAn> monConBan = monAnService.dsConBan();

        if (coTu(q, "doanh thu", "doanh so", "ban duoc bao nhieu tien", "thu duoc")) {
            return doanhThuHomNay(vaiTro).orElse("Xin lỗi, chỉ Quản lý mới xem được doanh thu.");
        }
        Optional<String> coBan = cauHoiCoBan(q, vaiTro, monConBan);
        if (coBan.isPresent()) {
            return coBan.get();
        }
        Optional<MonAn> mon = timMon(q, monAnService.dsTatCa());
        if (mon.isPresent() && (coTu(q, "gia", "bao nhieu", "nhieu tien", "con ban", "con khong", "het") || q.split(" ").length <= 4)) {
            MonAn m = mon.get();
            return m.getTenMon() + " giá " + tien(m.getDonGia()) + (m.isConBan() ? ", đang bán." : ", hiện đã ngừng bán.");
        }
        // "con ban" vua la "con ban (trong)" vua la "con ban (mon)": co chu "mon" thi hieu la hoi mon.
        if (!coTu(q, "mon") && coTu(q, "ban trong", "con ban", "ban nao", "co khach", "so do ban", "het ban")) {
            return tinhTrangBan();
        }
        if (!coTu(q, "trong") && coTu(q, "bao nhieu ban", "may ban", "tong so ban", "co bao nhieu ban")) {
            List<BanTrenSoDo> soDo = goiMonService.soDoBan();
            long coKhach = soDo.stream().filter(b -> b.hoaDon() != null).count();
            return "Nhà hàng có " + soDo.size() + " bàn, hiện " + coKhach + " bàn có khách và "
                    + (soDo.size() - coKhach) + " bàn trống.";
        }
        if (coTu(q, "bep", "cho lam", "mon cho", "dang lam", "chua len", "chua xong")) {
            return tinhTrangBep();
        }
        if (coTu(q, "thuc don", "menu", "mon gi", "mon nao", "co mon", "ds mon", "danh sach mon", "mon an", "mon con ban")) {
            if (monConBan.isEmpty()) {
                return "Hiện chưa có món nào đang bán.";
            }
            return "Thực đơn đang bán (" + monConBan.size() + " món):\n" + monConBan.stream()
                    .sorted(Comparator.comparing(MonAn::getTenMon))
                    .map(m -> "• " + m.getTenMon() + " – " + tien(m.getDonGia()))
                    .collect(Collectors.joining("\n"));
        }
        // Dat sau cac y dinh cu the: "giup toi xem pho bo gia bao nhieu" van tra loi gia.
        if (coTu(q, "giup", "huong dan", "help", "lam duoc gi", "hoi gi ", "biet gi ")) {
            return "Bạn đang đăng nhập với vai trò " + tenVaiTro(vaiTro) + ". " + GOI_Y;
        }
        if (coTu(q, "xin chao", "chao", "hello", "hi ", "alo")) {
            return "Chào bạn! " + GOI_Y;
        }
        if (coTu(q, "cam on", "thanks", "thank")) {
            return "Không có gì ạ! Cần gì cứ hỏi em nhé.";
        }
        return "Xin lỗi, em chưa hiểu câu hỏi. " + GOI_Y;
    }

    // ------------------------------------------------------------ KAN-24: cau hoi co ban

    /** Cau hoi thuong gap: gio mo cua, ngay gio, thanh toan, huong dan thao tac, mon re/dat nhat. */
    private Optional<String> cauHoiCoBan(String q, VaiTro vaiTro, List<MonAn> monConBan) {
        if (coTu(q, "mo cua", "dong cua", "gio lam viec", "gio mo", "gio dong")) {
            return Optional.of("Nhà hàng mở cửa " + gioMoCua + ".");
        }
        if (coTu(q, "hom nay ngay", "ngay may", "ngay bao nhieu", "may gio", "bay gio la", "gio hien tai", "thu may")) {
            return Optional.of("Bây giờ là " + LocalDateTime.now().format(DateTimeFormatter.ofPattern("HH:mm 'ngày' dd/MM/yyyy")) + ".");
        }
        if (coTu(q, "vat", "thue")) {
            return Optional.of("Hóa đơn cộng VAT " + vatPhanTram + "%, tính trên số tiền sau giảm giá.");
        }
        if (coTu(q, "giam gia", "khuyen mai", "chiet khau")) {
            return Optional.of("Thu ngân nhập giảm giá từ 0 đến " + com.nhom10.nhahang.service.ThanhToanService.GIAM_GIA_TOI_DA
                    + "% ở bước thanh toán; VAT " + vatPhanTram + "% tính trên số tiền sau giảm.");
        }
        if (coTu(q, "hinh thuc thanh toan", "thanh toan bang", "tra bang", "quet the", "nhan the", "chuyen khoan", "vnpay", "tra tien bang")) {
            return Optional.of("Nhà hàng nhận 4 hình thức: Tiền mặt, Chuyển khoản, Thẻ và VNPay (thanh toán trực tuyến).");
        }
        if (coTu(q, "cach thanh toan", "thanh toan the nao", "thanh toan nhu", "lam sao thanh toan", "lam sao de thanh toan",
                "tinh tien", "xuat hoa don", "in hoa don")) {
            String buoc = """
                    Cách thanh toán:
                    1. Vào Sơ đồ bàn, chọn bàn đang có khách.
                    2. Bấm "Thanh toán" (bếp phải làm xong hết các món).
                    3. Chọn hình thức, nhập giảm giá nếu có, bấm "Xác nhận thanh toán" (VNPay: "Chuyển sang VNPay").
                    4. In hóa đơn; bàn tự trở về trống.""";
            boolean duocThanhToan = vaiTro == VaiTro.THU_NGAN || vaiTro == VaiTro.QUAN_LY;
            return Optional.of(buoc + (duocThanhToan ? "" : "\nLưu ý: chỉ Thu ngân và Quản lý mới thanh toán được."));
        }
        if (coTu(q, "cach goi mon", "goi mon the nao", "goi mon nhu", "lam sao goi mon", "lam sao de goi mon", "order", "them mon")) {
            return Optional.of("""
                    Cách gọi món:
                    1. Vào Sơ đồ bàn, chọn bàn (bàn trống thì bấm "Mở bàn" trước).
                    2. Chọn món, nhập số lượng và ghi chú nếu có.
                    3. Bấm "Gọi món" – món được gửi ngay xuống màn hình Bếp.""");
        }
        if (coTu(q, "mo ban", "nhan khach", "xep ban")) {
            return Optional.of("Vào Sơ đồ bàn, chọn một bàn đang trống rồi bấm \"Mở bàn\" để bắt đầu phục vụ.");
        }
        if (coTu(q, "huy ban", "huy mo ban")) {
            return Optional.of("Chỉ hủy được bàn chưa gọi món nào: chọn bàn trên Sơ đồ bàn rồi bấm \"Hủy mở bàn\".");
        }
        if (coTu(q, "xoa mon", "bo mon", "goi nham", "huy mon")) {
            return Optional.of("Chọn bàn, bấm nút xóa cạnh món trong danh sách. Chỉ xóa được món bếp chưa bắt đầu làm.");
        }
        if (coTu(q, "bao xong", "nau xong", "lam xong", "danh dau xong", "bat dau lam")) {
            return Optional.of("Ở Màn hình bếp: món mới nằm ở cột \"Chờ làm\", bấm \"Bắt đầu làm\"; nấu xong bấm \"Xong\" để báo phục vụ.");
        }
        if (coTu(q, "re nhat", "dat nhat", "mac nhat", "dat tien nhat")) {
            if (monConBan.isEmpty()) {
                return Optional.of("Hiện chưa có món nào đang bán.");
            }
            boolean re = coTu(q, "re nhat");
            MonAn m = monConBan.stream()
                    .min(re ? Comparator.comparing(MonAn::getDonGia) : Comparator.comparing(MonAn::getDonGia).reversed())
                    .get();
            return Optional.of("Món " + (re ? "rẻ" : "đắt") + " nhất đang bán: " + m.getTenMon() + " – " + tien(m.getDonGia()) + ".");
        }
        return Optional.empty();
    }

    private String tinhTrangBan() {
        List<BanTrenSoDo> soDo = goiMonService.soDoBan();
        List<String> trong = soDo.stream().filter(b -> b.hoaDon() == null)
                .map(b -> b.ban().getTenBan() + " (" + b.ban().getKhuVuc().getTenKV() + ", " + b.ban().getSoGhe() + " ghế)")
                .toList();
        long coKhach = soDo.size() - trong.size();
        if (trong.isEmpty()) {
            return "Hiện đã hết bàn trống (" + coKhach + "/" + soDo.size() + " bàn có khách).";
        }
        return "Còn " + trong.size() + "/" + soDo.size() + " bàn trống:\n• " + String.join("\n• ", trong);
    }

    private String tinhTrangBep() {
        List<ChiTietHoaDon> cho = bepService.monChuaXong();
        if (cho.isEmpty()) {
            return "Bếp đang không còn món nào chờ. 👍";
        }
        long choLam = cho.stream().filter(c -> c.getTrangThaiBep() == TrangThaiBep.CHO_LAM).count();
        long dangLam = cho.size() - choLam;
        return "Bếp còn " + cho.size() + " món chưa xong: " + choLam + " món chờ làm, " + dangLam
                + " món đang làm. Món gọi sớm nhất: " + cho.get(0).getTenMon() + " (" + cho.get(0).getHoaDon().getBan().getTenBan() + ").";
    }

    private Optional<String> doanhThuHomNay(VaiTro vaiTro) {
        if (vaiTro != VaiTro.QUAN_LY) {
            return Optional.empty();
        }
        LocalDate homNay = LocalDate.now();
        var bc = baoCaoService.doanhThu(homNay, homNay);
        return Optional.of("Doanh thu hôm nay: " + tien(bc.tongDoanhThu()) + " từ " + bc.soHoaDon() + " hóa đơn đã thanh toán"
                + (bc.monBanChay().isEmpty() ? "." : ". Món bán chạy nhất: " + bc.monBanChay().get(0).tenMon() + "."));
    }

    // ------------------------------------------------------------ tien ich

    private static Optional<MonAn> timMon(String q, List<MonAn> tatCa) {
        // Uu tien ten dai nhat de "bo luc lac" thang "bo".
        return tatCa.stream()
                .filter(m -> q.contains(boDau(m.getTenMon())))
                .max(Comparator.comparingInt(m -> m.getTenMon().length()));
    }

    static boolean coTu(String q, String... tuKhoa) {
        String dem = " " + q + " ";
        for (String t : tuKhoa) {
            if (dem.contains(t.endsWith(" ") ? " " + t : t)) {
                return true;
            }
        }
        return false;
    }

    /** Chuyen ve chu thuong khong dau, bo dau cau, gop khoang trang. */
    static String boDau(String s) {
        String n = Normalizer.normalize(s.toLowerCase(Locale.ROOT), Normalizer.Form.NFD)
                .replaceAll("\\p{M}", "")
                .replace('đ', 'd');
        return n.replaceAll("[^a-z0-9 ]", " ").replaceAll("\\s+", " ").trim();
    }

    private static String tien(BigDecimal so) {
        return NumberFormat.getNumberInstance(Locale.of("vi", "VN")).format(so) + " đ";
    }

    private static String tenVaiTro(VaiTro v) {
        return switch (v) {
            case QUAN_LY -> "Quản lý";
            case THU_NGAN -> "Thu ngân";
            case PHUC_VU -> "Phục vụ";
            case BEP -> "Bếp";
        };
    }

    public record TraLoi(String noiDung) {
    }
}
