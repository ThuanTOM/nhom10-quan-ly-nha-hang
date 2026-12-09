package com.nhom10.nhahang.service;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import java.math.BigDecimal;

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

/** KAN-16: tinh tien va thanh toan. VAT mac dinh 8%. */
@SpringBootTest
@Transactional
class ThanhToanServiceTest {

    @Autowired
    ThanhToanService thanhToanService;

    @Autowired
    GoiMonService goiMonService;

    @Autowired
    BanService banService;

    @Autowired
    MonAnRepository monAnRepository;

    Ban ban;
    HoaDon hoaDon;

    @BeforeEach
    void chuanBi() {
        KhuVuc kv = banService.themKhuVuc("KV test thanh toán");
        ban = banService.themBan("Bàn TT1", 4, kv.getMaKV());
        MonAn pho = monAnRepository.save(new MonAn(null, "Phở TT", new BigDecimal("55000"), true));
        MonAn tra = monAnRepository.save(new MonAn(null, "Trà TT", new BigDecimal("5000"), true));
        hoaDon = goiMonService.moBan(ban.getMaBan(), "A");
        goiMonService.themMon(hoaDon.getMaHD(), pho.getMaMon(), 2, null);
        hoaDon = goiMonService.themMon(hoaDon.getMaHD(), tra.getMaMon(), 2, null); // tam tinh 120.000
    }

    private void bepLamXongHet() {
        hoaDon.getChiTiet().forEach(c -> c.setTrangThaiBep(TrangThaiBep.DA_XONG));
    }

    private static void bang(String mongDoi, BigDecimal thucTe) {
        assertEquals(0, new BigDecimal(mongDoi).compareTo(thucTe), "mong doi " + mongDoi + " nhung la " + thucTe);
    }

    @Test
    void tinhTienCoGiamGiaVaVat() {
        // 120.000 - 10% (12.000) = 108.000; VAT 8% = 8.640; tong 116.640
        var bt = thanhToanService.xemTruoc(hoaDon.getMaHD(), 10);
        bang("120000", bt.tamTinh());
        bang("12000", bt.tienGiam());
        bang("8640", bt.tienVat());
        bang("116640", bt.tongTien());
    }

    @Test
    void lamTronDenDong() {
        // 33.333 x 8% = 2.666,64 -> 2.667
        var bt = thanhToanService.tinhTien(new BigDecimal("33333"), 0);
        bang("2667", bt.tienVat());
        bang("36000", bt.tongTien());
    }

    @Test
    void khongChoGiamGiaQuaGioiHan() {
        assertThrows(LoiNghiepVu.class, () -> thanhToanService.xemTruoc(hoaDon.getMaHD(), 60));
        assertThrows(LoiNghiepVu.class, () -> thanhToanService.xemTruoc(hoaDon.getMaHD(), -5));
    }

    @Test
    void khongThanhToanKhiBepChuaLamXong() {
        assertThrows(LoiNghiepVu.class,
                () -> thanhToanService.thanhToan(hoaDon.getMaHD(), 0, "TIEN_MAT", "Thu ngân"));
    }

    @Test
    void thanhToanXongThiTraBanVaDongHoaDon() {
        bepLamXongHet();
        HoaDon hd = thanhToanService.thanhToan(hoaDon.getMaHD(), 0, "CHUYEN_KHOAN", "Trần Thị Thu");
        assertEquals(TrangThaiHoaDon.DA_THANH_TOAN, hd.getTrangThai());
        bang("129600", hd.getTongTien()); // 120.000 + 8%
        assertEquals(TrangThaiBan.TRONG, banService.layBan(ban.getMaBan()).getTrangThai());
        // Hoa don da dong: khong goi them mon, khong thanh toan lan hai
        assertThrows(LoiNghiepVu.class,
                () -> thanhToanService.thanhToan(hoaDon.getMaHD(), 0, "TIEN_MAT", "Thu ngân"));
    }

    @Test
    void hinhThucThanhToanPhaiHopLe() {
        bepLamXongHet();
        assertThrows(LoiNghiepVu.class,
                () -> thanhToanService.thanhToan(hoaDon.getMaHD(), 0, "BITCOIN", "Thu ngân"));
    }
}
