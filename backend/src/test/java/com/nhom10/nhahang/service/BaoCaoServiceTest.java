package com.nhom10.nhahang.service;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;

import java.math.BigDecimal;
import java.time.LocalDate;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.Ban;
import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.KhuVuc;
import com.nhom10.nhahang.entity.MonAn;
import com.nhom10.nhahang.entity.TrangThaiBep;
import com.nhom10.nhahang.repository.MonAnRepository;

/** KAN-17: bao cao doanh thu. Moi test rollback nen chi thay hoa don cua chinh no. */
@SpringBootTest
@Transactional
class BaoCaoServiceTest {

    @Autowired
    BaoCaoService baoCaoService;

    @Autowired
    ThanhToanService thanhToanService;

    @Autowired
    GoiMonService goiMonService;

    @Autowired
    BanService banService;

    @Autowired
    MonAnRepository monAnRepository;

    private void banVaThanhToan(Ban ban, MonAn mon, int soLuong) {
        HoaDon hd = goiMonService.moBan(ban.getMaBan(), "A");
        hd = goiMonService.themMon(hd.getMaHD(), mon.getMaMon(), soLuong, null);
        hd.getChiTiet().forEach(c -> c.setTrangThaiBep(TrangThaiBep.DA_XONG));
        thanhToanService.thanhToan(hd.getMaHD(), 0, "TIEN_MAT", "Thu ngân");
    }

    @Test
    void tongHopDoanhThuVaMonBanChayTrongNgay() {
        KhuVuc kv = banService.themKhuVuc("KV test báo cáo");
        Ban b1 = banService.themBan("Bàn BC1", 4, kv.getMaKV());
        Ban b2 = banService.themBan("Bàn BC2", 4, kv.getMaKV());
        MonAn pho = monAnRepository.save(new MonAn(null, "Phở BC", new BigDecimal("50000"), true));
        MonAn tra = monAnRepository.save(new MonAn(null, "Trà BC", new BigDecimal("10000"), true));
        banVaThanhToan(b1, pho, 2); // 100.000 + 8% = 108.000
        banVaThanhToan(b2, tra, 5); // 50.000 + 8% = 54.000

        LocalDate homNay = LocalDate.now();
        var bc = baoCaoService.doanhThu(homNay, homNay);
        assertEquals(2, bc.soHoaDon());
        assertEquals(0, new BigDecimal("162000").compareTo(bc.tongDoanhThu()));
        assertEquals(0, new BigDecimal("81000").compareTo(bc.trungBinhHoaDon()));
        assertEquals("Trà BC", bc.monBanChay().get(0).tenMon()); // 5 phan > 2 phan
        assertEquals(5, bc.monBanChay().get(0).soLuong());
    }

    @Test
    void moiNgayTrongKhoangDeuCoDongKeCaNgayKhongBan() {
        LocalDate den = LocalDate.now().minusYears(5);
        var bc = baoCaoService.doanhThu(den.minusDays(6), den);
        assertEquals(7, bc.theoNgay().size());
        assertEquals(0, bc.soHoaDon());
        assertEquals(0, BigDecimal.ZERO.compareTo(bc.tongDoanhThu()));
    }

    @Test
    void tuNgaySauDenNgayThiBaoLoi() {
        LocalDate homNay = LocalDate.now();
        assertThrows(LoiNghiepVu.class, () -> baoCaoService.doanhThu(homNay, homNay.minusDays(1)));
    }
}
