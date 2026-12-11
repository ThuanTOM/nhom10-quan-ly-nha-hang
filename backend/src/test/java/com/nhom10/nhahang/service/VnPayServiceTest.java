package com.nhom10.nhahang.service;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.math.BigDecimal;
import java.net.URLDecoder;
import java.nio.charset.StandardCharsets;
import java.util.Map;
import java.util.TreeMap;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.Ban;
import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.KhuVuc;
import com.nhom10.nhahang.entity.MonAn;
import com.nhom10.nhahang.entity.TrangThaiBan;
import com.nhom10.nhahang.entity.TrangThaiBep;
import com.nhom10.nhahang.entity.TrangThaiHoaDon;
import com.nhom10.nhahang.repository.MonAnRepository;

/** KAN-22: ky/kiem chu ky VNPay va luong ghi nhan ket qua. Dung ma TMN va secret gia, khong goi VNPay that. */
@SpringBootTest(properties = { "vnpay.tmn-code=TESTTMN1", "vnpay.hash-secret=BIMATTHUNGHIEM0123456789" })
@Transactional
class VnPayServiceTest {

    static final String SECRET = "BIMATTHUNGHIEM0123456789";

    @Autowired
    VnPayService vnPayService;
    @Autowired
    GoiMonService goiMonService;
    @Autowired
    BanService banService;
    @Autowired
    MonAnRepository monAnRepository;
    @Autowired
    ThanhToanService thanhToanService;

    Ban ban;
    HoaDon hoaDon;
    MonAn pho;

    @BeforeEach
    void chuanBi() {
        KhuVuc kv = banService.themKhuVuc("KV test VNPay");
        ban = banService.themBan("Bàn VNP1", 4, kv.getMaKV());
        pho = monAnRepository.save(new MonAn(null, "Phở VNP", new BigDecimal("55000"), true));
        hoaDon = goiMonService.moBan(ban.getMaBan(), "A");
        hoaDon = goiMonService.themMon(hoaDon.getMaHD(), pho.getMaMon(), 2, null); // 110.000 + VAT 8% = 118.800
        hoaDon.getChiTiet().forEach(c -> c.setTrangThaiBep(TrangThaiBep.DA_XONG));
    }

    private static Map<String, String> tachThamSo(String url) {
        Map<String, String> m = new TreeMap<>();
        for (String cap : url.substring(url.indexOf('?') + 1).split("&")) {
            String[] kv = cap.split("=", 2);
            m.put(kv[0], URLDecoder.decode(kv[1], StandardCharsets.US_ASCII));
        }
        return m;
    }

    /** Gia lap tham so VNPay gui ve, ky bang dung secret. */
    private static Map<String, String> vnpTraVe(Map<String, String> gui, String soTien, String maPhanHoi) {
        Map<String, String> p = new TreeMap<>();
        p.put("vnp_TmnCode", gui.get("vnp_TmnCode"));
        p.put("vnp_TxnRef", gui.get("vnp_TxnRef"));
        p.put("vnp_Amount", soTien);
        p.put("vnp_OrderInfo", gui.get("vnp_OrderInfo"));
        p.put("vnp_ResponseCode", maPhanHoi);
        p.put("vnp_TransactionStatus", maPhanHoi);
        p.put("vnp_TransactionNo", "14123456");
        p.put("vnp_BankCode", "NCB");
        p.put("vnp_PayDate", "20261211160000");
        p.put("vnp_SecureHash", VnPayService.hmacSha512(SECRET, VnPayService.chuoiKy(p)));
        return p;
    }

    @Test
    void hmacSha512DungVectorChuan() {
        assertEquals("b42af09057bac1e2d41708e48a902e09b5ff7f12ab428a4fe86653c73dd248fb"
                + "82f948a549f7b791a5b41915ee4d1ec3935357e4e2317250d0372afa2ebeeb3a",
                VnPayService.hmacSha512("key", "The quick brown fox jumps over the lazy dog"));
    }

    @Test
    void urlThanhToanDungThamSoVaChuKy() {
        String url = vnPayService.taoUrlThanhToan(hoaDon.getMaHD(), 0, "Thu ngân A", "127.0.0.1");
        assertTrue(url.startsWith("https://sandbox.vnpayment.vn/paymentv2/vpcpay.html?"));
        Map<String, String> p = tachThamSo(url);
        assertEquals("11880000", p.get("vnp_Amount"), "118.800 đ x 100");
        assertEquals("TESTTMN1", p.get("vnp_TmnCode"));
        assertEquals("2.1.0", p.get("vnp_Version"));
        String chuKy = p.remove("vnp_SecureHash");
        assertEquals(VnPayService.hmacSha512(SECRET, VnPayService.chuoiKy(p)), chuKy);
    }

    @Test
    void thanhCongThiGhiNhanHoaDonVaChiGhiNhanMotLan() {
        Map<String, String> gui = tachThamSo(vnPayService.taoUrlThanhToan(hoaDon.getMaHD(), 0, "Thu ngân A", "127.0.0.1"));
        Map<String, String> traVe = vnpTraVe(gui, gui.get("vnp_Amount"), "00");

        VnPayService.KetQua kq = vnPayService.xuLyKetQua(traVe);
        assertEquals("00", kq.rspCode());
        assertTrue(kq.thanhCong());
        assertEquals(TrangThaiHoaDon.DA_THANH_TOAN, hoaDon.getTrangThai());
        assertEquals("VNPAY", hoaDon.getHinhThucThanhToan());
        assertEquals(TrangThaiBan.TRONG, ban.getTrangThai());

        assertEquals("02", vnPayService.xuLyKetQua(traVe).rspCode(), "IPN + Return URL không ghi nhận 2 lần");
    }

    @Test
    void saiChuKyHoacSaiSoTienThiKhongGhiNhan() {
        Map<String, String> gui = tachThamSo(vnPayService.taoUrlThanhToan(hoaDon.getMaHD(), 0, "Thu ngân A", "127.0.0.1"));
        Map<String, String> giaMao = vnpTraVe(gui, gui.get("vnp_Amount"), "00");
        giaMao.put("vnp_Amount", "100"); // sua so tien sau khi ky
        assertEquals("97", vnPayService.xuLyKetQua(giaMao).rspCode());

        assertEquals("04", vnPayService.xuLyKetQua(vnpTraVe(gui, "100", "00")).rspCode());
        assertEquals(TrangThaiHoaDon.DANG_PHUC_VU, hoaDon.getTrangThai());
    }

    @Test
    void khachHuyThiHoaDonGiuNguyen() {
        Map<String, String> gui = tachThamSo(vnPayService.taoUrlThanhToan(hoaDon.getMaHD(), 0, "Thu ngân A", "127.0.0.1"));
        VnPayService.KetQua kq = vnPayService.xuLyKetQua(vnpTraVe(gui, gui.get("vnp_Amount"), "24"));
        assertEquals("00", kq.rspCode());
        assertFalse(kq.thanhCong());
        assertEquals(TrangThaiHoaDon.DANG_PHUC_VU, hoaDon.getTrangThai());
    }

    @Test
    void hoaDonDoiSauKhiTaoGiaoDichThiKhongGhiNhan() {
        Map<String, String> gui = tachThamSo(vnPayService.taoUrlThanhToan(hoaDon.getMaHD(), 0, "Thu ngân A", "127.0.0.1"));
        HoaDon hd = goiMonService.themMon(hoaDon.getMaHD(), pho.getMaMon(), 1, null);
        hd.getChiTiet().forEach(c -> c.setTrangThaiBep(TrangThaiBep.DA_XONG));
        VnPayService.KetQua kq = vnPayService.xuLyKetQua(vnpTraVe(gui, gui.get("vnp_Amount"), "00"));
        assertFalse(kq.thanhCong());
        assertTrue(kq.thongBao().contains("hoàn tiền"), kq.thongBao());
        assertEquals(TrangThaiHoaDon.DANG_PHUC_VU, hd.getTrangThai());
    }

    @Test
    void khongChoTaoKhiBepChuaXongVaKhongChoChonVnPayTaiQuay() {
        goiMonService.themMon(hoaDon.getMaHD(), pho.getMaMon(), 1, null);
        assertThrows(LoiNghiepVu.class,
                () -> vnPayService.taoUrlThanhToan(hoaDon.getMaHD(), 0, "Thu ngân A", "127.0.0.1"));
        // Thanh toan tai quay khong nhan hinh thuc VNPAY: VNPAY chi do cong thanh toan xac nhan.
        assertThrows(LoiNghiepVu.class, () -> thanhToanService.thanhToan(hoaDon.getMaHD(), 0, "VNPAY", "Thu ngân A"));
    }

}
