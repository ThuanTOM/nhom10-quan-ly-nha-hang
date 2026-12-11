package com.nhom10.nhahang.service;

import java.math.BigDecimal;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.security.InvalidKeyException;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.time.LocalDateTime;
import java.time.ZoneId;
import java.time.ZonedDateTime;
import java.time.format.DateTimeFormatter;
import java.util.HashMap;
import java.util.HexFormat;
import java.util.Map;
import java.util.Optional;
import java.util.TreeMap;
import java.util.concurrent.ThreadLocalRandom;
import java.util.stream.Collectors;

import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.GiaoDichVnPay;
import com.nhom10.nhahang.entity.GiaoDichVnPay.TrangThai;
import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.TrangThaiHoaDon;
import com.nhom10.nhahang.repository.GiaoDichVnPayRepository;
import com.nhom10.nhahang.repository.HoaDonRepository;

/**
 * KAN-22: thanh toan qua cong VNPay (API phien ban 2.1.0, moi truong sandbox).
 * Chuoi ky = cac tham so vnp_* sap xep theo ten, noi "ten=URLEncode(gia tri)" bang "&",
 * ky HMAC-SHA512 bang hash secret. Ket qua (IPN hoac Return URL) phai khop chu ky va so tien
 * moi duoc ghi nhan, va moi giao dich chi ghi nhan mot lan.
 */
@Service
@Transactional
public class VnPayService {

    static final String PHIEN_BAN = "2.1.0";
    static final String HINH_THUC = "VNPAY";
    static final int PHUT_HET_HAN = 15;
    private static final ZoneId GIO_VN = ZoneId.of("Asia/Ho_Chi_Minh");
    private static final DateTimeFormatter DINH_DANG_NGAY = DateTimeFormatter.ofPattern("yyyyMMddHHmmss");

    private final ThanhToanService thanhToanService;
    private final GiaoDichVnPayRepository giaoDichRepository;
    private final HoaDonRepository hoaDonRepository;
    private final String tmnCode;
    private final String hashSecret;
    private final String payUrl;
    private final String returnUrl;

    public VnPayService(ThanhToanService thanhToanService, GiaoDichVnPayRepository giaoDichRepository,
            HoaDonRepository hoaDonRepository,
            @Value("${vnpay.tmn-code:}") String tmnCode,
            @Value("${vnpay.hash-secret:}") String hashSecret,
            @Value("${vnpay.pay-url}") String payUrl,
            @Value("${vnpay.return-url}") String returnUrl) {
        this.thanhToanService = thanhToanService;
        this.giaoDichRepository = giaoDichRepository;
        this.hoaDonRepository = hoaDonRepository;
        this.tmnCode = tmnCode.trim();
        this.hashSecret = hashSecret.trim();
        this.payUrl = payUrl;
        this.returnUrl = returnUrl;
    }

    public boolean daCauHinh() {
        return !tmnCode.isEmpty() && !hashSecret.isEmpty();
    }

    /** Tao giao dich cho va tra ve URL chuyen sang trang thanh toan VNPay. */
    public String taoUrlThanhToan(Long maHD, int giamGiaPhanTram, String thuNgan, String ipNguoiDung) {
        if (!daCauHinh()) {
            throw new LoiNghiepVu(HttpStatus.SERVICE_UNAVAILABLE,
                    "Chưa cấu hình VNPay (thiếu VNPAY_TMN_CODE / VNPAY_HASH_SECRET trên máy chủ)");
        }
        BigDecimal soTien = thanhToanService.kiemTraTruocThanhToan(maHD, giamGiaPhanTram).tongTien();

        ZonedDateTime bayGio = ZonedDateTime.now(GIO_VN);
        GiaoDichVnPay gd = new GiaoDichVnPay();
        gd.setMaGiaoDich(maHD + "-" + bayGio.format(DINH_DANG_NGAY) + ThreadLocalRandom.current().nextInt(100, 1000));
        gd.setMaHD(maHD);
        gd.setGiamGiaPhanTram(giamGiaPhanTram);
        gd.setSoTien(soTien);
        gd.setThuNgan(thuNgan);
        gd.setTaoLuc(LocalDateTime.now());
        giaoDichRepository.save(gd);

        Map<String, String> p = new TreeMap<>();
        p.put("vnp_Version", PHIEN_BAN);
        p.put("vnp_Command", "pay");
        p.put("vnp_TmnCode", tmnCode);
        p.put("vnp_Amount", soTien.movePointRight(2).toBigIntegerExact().toString());
        p.put("vnp_CurrCode", "VND");
        p.put("vnp_TxnRef", gd.getMaGiaoDich());
        p.put("vnp_OrderInfo", "Thanh toan hoa don " + maHD);
        p.put("vnp_OrderType", "other");
        p.put("vnp_Locale", "vn");
        p.put("vnp_ReturnUrl", returnUrl);
        p.put("vnp_IpAddr", ipNguoiDung == null || ipNguoiDung.contains(":") ? "127.0.0.1" : ipNguoiDung);
        p.put("vnp_CreateDate", bayGio.format(DINH_DANG_NGAY));
        p.put("vnp_ExpireDate", bayGio.plusMinutes(PHUT_HET_HAN).format(DINH_DANG_NGAY));

        String query = p.entrySet().stream()
                .map(e -> maHoa(e.getKey()) + "=" + maHoa(e.getValue()))
                .collect(Collectors.joining("&"));
        return payUrl + "?" + query + "&vnp_SecureHash=" + kyChuoi(chuoiKy(p));
    }

    /**
     * Xu ly ket qua VNPay gui ve (IPN hoac tham so tren Return URL). Khong nem loi:
     * moi tinh huong deu tra ve ma phan hoi theo dac ta IPN cua VNPay.
     */
    public KetQua xuLyKetQua(Map<String, String> thamSo) {
        Map<String, String> p = new TreeMap<>();
        thamSo.forEach((k, v) -> {
            if (k.startsWith("vnp_") && v != null && !v.isEmpty()) {
                p.put(k, v);
            }
        });
        String chuKy = p.remove("vnp_SecureHash");
        p.remove("vnp_SecureHashType");
        if (!daCauHinh() || chuKy == null || !bangNhau(kyChuoi(chuoiKy(p)), chuKy.toLowerCase())) {
            return KetQua.loi("97", "Invalid signature", "Chữ ký không hợp lệ, không ghi nhận kết quả.");
        }
        Optional<GiaoDichVnPay> timThay = giaoDichRepository.findById(p.getOrDefault("vnp_TxnRef", ""));
        if (timThay.isEmpty()) {
            return KetQua.loi("01", "Order not found", "Không tìm thấy giao dịch.");
        }
        GiaoDichVnPay gd = timThay.get();
        String soTienVnp = gd.getSoTien().movePointRight(2).toBigIntegerExact().toString();
        if (!soTienVnp.equals(p.get("vnp_Amount"))) {
            return KetQua.loi("04", "Invalid amount", "Số tiền không khớp với giao dịch.");
        }
        if (gd.getTrangThai() != TrangThai.CHO_THANH_TOAN) {
            return new KetQua("02", "Order already confirmed", gd.getTrangThai() == TrangThai.THANH_CONG,
                    gd.getMaHD(), gd.getSoTien(), "Giao dịch đã được ghi nhận trước đó.");
        }

        gd.setMaPhanHoi(p.get("vnp_ResponseCode"));
        gd.setMaGiaoDichVnp(p.get("vnp_TransactionNo"));
        gd.setNganHang(p.get("vnp_BankCode"));
        gd.setCapNhatLuc(LocalDateTime.now());
        boolean vnpThanhCong = "00".equals(p.get("vnp_ResponseCode"))
                && "00".equals(p.getOrDefault("vnp_TransactionStatus", "00"));
        if (!vnpThanhCong) {
            gd.setTrangThai(TrangThai.THAT_BAI);
            return new KetQua("00", "Confirm Success", false, gd.getMaHD(), gd.getSoTien(),
                    "Thanh toán VNPay không thành công (mã " + p.get("vnp_ResponseCode") + "). Hóa đơn vẫn chờ thanh toán.");
        }

        // Tien da tru ben VNPay; kiem tra hoa don con dung nhu luc tao giao dich (khong nem loi de giu giao dich).
        String vanDe = vanDeHoaDon(gd);
        if (vanDe != null) {
            gd.setTrangThai(TrangThai.THAT_BAI);
            return new KetQua("00", "Confirm Success", false, gd.getMaHD(), gd.getSoTien(),
                    vanDe + " Khách đã trả tiền qua VNPay (mã GD " + gd.getMaGiaoDichVnp() + "), Quản lý cần hoàn tiền.");
        }
        thanhToanService.ghiNhan(gd.getMaHD(), gd.getGiamGiaPhanTram(), HINH_THUC, gd.getThuNgan());
        gd.setTrangThai(TrangThai.THANH_CONG);
        return new KetQua("00", "Confirm Success", true, gd.getMaHD(), gd.getSoTien(),
                "Thanh toán VNPay thành công.");
    }

    private String vanDeHoaDon(GiaoDichVnPay gd) {
        HoaDon hd = hoaDonRepository.findById(gd.getMaHD()).orElse(null);
        if (hd == null || hd.getTrangThai() != TrangThaiHoaDon.DANG_PHUC_VU) {
            return "Hóa đơn #" + gd.getMaHD() + " không còn chờ thanh toán.";
        }
        Optional<String> vanDe = ThanhToanService.vanDeTruocThanhToan(hd);
        if (vanDe.isPresent()) {
            return vanDe.get() + ".";
        }
        BigDecimal tongHienTai = thanhToanService.tinhTien(hd.tinhTamTinh(), gd.getGiamGiaPhanTram()).tongTien();
        if (tongHienTai.compareTo(gd.getSoTien()) != 0) {
            return "Hóa đơn đã thay đổi sau khi tạo giao dịch.";
        }
        return null;
    }

    // ------------------------------------------------------------ ky HMAC-SHA512

    static String chuoiKy(Map<String, String> thamSoDaSapXep) {
        return thamSoDaSapXep.entrySet().stream()
                .map(e -> e.getKey() + "=" + maHoa(e.getValue()))
                .collect(Collectors.joining("&"));
    }

    String kyChuoi(String duLieu) {
        return hmacSha512(hashSecret, duLieu);
    }

    static String hmacSha512(String khoa, String duLieu) {
        try {
            Mac mac = Mac.getInstance("HmacSHA512");
            mac.init(new SecretKeySpec(khoa.getBytes(StandardCharsets.UTF_8), "HmacSHA512"));
            return HexFormat.of().formatHex(mac.doFinal(duLieu.getBytes(StandardCharsets.UTF_8)));
        } catch (NoSuchAlgorithmException | InvalidKeyException e) {
            throw new IllegalStateException("Không ký được dữ liệu VNPay", e);
        }
    }

    private static String maHoa(String s) {
        return URLEncoder.encode(s, StandardCharsets.US_ASCII);
    }

    private static boolean bangNhau(String a, String b) {
        return MessageDigest.isEqual(a.getBytes(StandardCharsets.US_ASCII), b.getBytes(StandardCharsets.US_ASCII));
    }

    /** rspCode/message theo dac ta IPN; thanhCong = hoa don da duoc ghi nhan thanh toan. */
    public record KetQua(String rspCode, String message, boolean thanhCong, Long maHD, BigDecimal soTien,
            String thongBao) {
        static KetQua loi(String rspCode, String message, String thongBao) {
            return new KetQua(rspCode, message, false, null, null, thongBao);
        }

        public Map<String, String> phanHoiIpn() {
            Map<String, String> m = new HashMap<>();
            m.put("RspCode", rspCode);
            m.put("Message", message);
            return m;
        }
    }
}
