package com.nhom10.nhahang.chatbot;

import java.math.BigDecimal;
import java.text.Normalizer;
import java.text.NumberFormat;
import java.time.LocalDate;
import java.util.Comparator;
import java.util.List;
import java.util.Locale;
import java.util.Optional;
import java.util.stream.Collectors;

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
 * KAN-21: chatbot ho tro nhan vien. Che do mac dinh (BOT) nhan dien y dinh tu cau hoi
 * tieng Viet (co dau hoac khong dau) va tra loi bang du lieu that. Neu TroLyAi dang bat
 * thi gui cung du lieu do (da loc theo quyen) cho AI tra loi tu nhien hon.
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
            • "Doanh thu hôm nay?" (chỉ Quản lý)""";

    private final MonAnService monAnService;
    private final GoiMonService goiMonService;
    private final BepService bepService;
    private final BaoCaoService baoCaoService;
    private final TroLyAi troLyAi;

    public ChatbotService(MonAnService monAnService, GoiMonService goiMonService, BepService bepService,
            BaoCaoService baoCaoService, TroLyAi troLyAi) {
        this.monAnService = monAnService;
        this.goiMonService = goiMonService;
        this.bepService = bepService;
        this.baoCaoService = baoCaoService;
        this.troLyAi = troLyAi;
    }

    public TraLoi traLoi(String cauHoi, PhienDangNhap phien) {
        String cau = cauHoi == null ? "" : cauHoi.trim();
        if (cau.isEmpty()) {
            throw LoiNghiepVu.khongHopLe("Vui lòng nhập câu hỏi");
        }
        if (cau.length() > DO_DAI_TOI_DA) {
            throw LoiNghiepVu.khongHopLe("Câu hỏi tối đa " + DO_DAI_TOI_DA + " ký tự");
        }
        if (troLyAi.dangBat()) {
            Optional<String> ai = troLyAi.traLoi(cau, duLieuChoAi(phien.vaiTro()), tenVaiTro(phien.vaiTro()));
            if (ai.isPresent()) {
                return new TraLoi(ai.get(), "AI");
            }
        }
        return new TraLoi(traLoiBot(cau, phien.vaiTro()), "BOT");
    }

    // ------------------------------------------------------------ che do bot

    String traLoiBot(String cauHoi, VaiTro vaiTro) {
        String q = boDau(cauHoi);
        List<MonAn> monConBan = monAnService.dsConBan();

        if (coTu(q, "doanh thu", "doanh so", "ban duoc bao nhieu tien", "thu duoc")) {
            return doanhThuHomNay(vaiTro).orElse("Xin lỗi, chỉ Quản lý mới xem được doanh thu.");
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
        if (coTu(q, "xin chao", "chao", "hello", "hi ", "alo")) {
            return "Chào bạn! " + GOI_Y;
        }
        if (coTu(q, "cam on", "thanks", "thank")) {
            return "Không có gì ạ! Cần gì cứ hỏi em nhé.";
        }
        return "Xin lỗi, em chưa hiểu câu hỏi. " + GOI_Y;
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

    // ------------------------------------------------------------ du lieu cho AI (loc theo quyen)

    String duLieuChoAi(VaiTro vaiTro) {
        StringBuilder sb = new StringBuilder();
        sb.append("[Thực đơn đang bán]\n");
        monAnService.dsConBan().forEach(m -> sb.append("- ").append(m.getTenMon()).append(": ").append(tien(m.getDonGia())).append('\n'));
        sb.append("[Tình trạng bàn]\n").append(tinhTrangBan()).append('\n');
        sb.append("[Bếp]\n").append(tinhTrangBep()).append('\n');
        sb.append("[Doanh thu hôm nay]\n")
                .append(doanhThuHomNay(vaiTro).orElse("Không có quyền xem (chỉ Quản lý)."))
                .append('\n');
        return sb.toString();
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

    public record TraLoi(String noiDung, String cheDo) {
    }
}
