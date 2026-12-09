package com.nhom10.nhahang.service;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.math.BigDecimal;
import java.util.List;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.Ban;
import com.nhom10.nhahang.entity.ChiTietHoaDon;
import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.KhuVuc;
import com.nhom10.nhahang.entity.MonAn;
import com.nhom10.nhahang.entity.TrangThaiBep;
import com.nhom10.nhahang.repository.MonAnRepository;

/** KAN-15: man hinh bep. */
@SpringBootTest
@Transactional
class BepServiceTest {

    @Autowired
    BepService bepService;

    @Autowired
    GoiMonService goiMonService;

    @Autowired
    BanService banService;

    @Autowired
    MonAnRepository monAnRepository;

    HoaDon hoaDon;
    MonAn pho;
    MonAn com;

    @BeforeEach
    void chuanBi() {
        KhuVuc kv = banService.themKhuVuc("KV test bếp");
        Ban ban = banService.themBan("Bàn B1", 4, kv.getMaKV());
        pho = monAnRepository.save(new MonAn(null, "Phở bếp test", new BigDecimal("55000"), true));
        com = monAnRepository.save(new MonAn(null, "Cơm bếp test", new BigDecimal("65000"), true));
        hoaDon = goiMonService.moBan(ban.getMaBan(), "A");
    }

    private List<ChiTietHoaDon> monCuaBanTest() {
        return bepService.monChuaXong().stream()
                .filter(c -> c.getHoaDon().getMaHD().equals(hoaDon.getMaHD()))
                .toList();
    }

    @Test
    void monMoiGoiHienOManHinhBepTheoThuTuGoi() {
        goiMonService.themMon(hoaDon.getMaHD(), pho.getMaMon(), 1, null);
        goiMonService.themMon(hoaDon.getMaHD(), com.getMaMon(), 2, "không cay");
        List<ChiTietHoaDon> ds = monCuaBanTest();
        assertEquals(2, ds.size());
        assertEquals("Phở bếp test", ds.get(0).getTenMon());
        assertEquals("không cay", ds.get(1).getGhiChu());
    }

    @Test
    void danhDauXongThiMonBienKhoiManHinhBep() {
        HoaDon hd = goiMonService.themMon(hoaDon.getMaHD(), pho.getMaMon(), 1, null);
        Long id = hd.getChiTiet().get(0).getId();
        bepService.capNhatTrangThai(id, TrangThaiBep.DANG_LAM);
        assertEquals(1, monCuaBanTest().size());
        bepService.capNhatTrangThai(id, TrangThaiBep.DA_XONG);
        assertTrue(monCuaBanTest().isEmpty());
    }

    @Test
    void khongChoQuayLaiTrangThaiTruoc() {
        HoaDon hd = goiMonService.themMon(hoaDon.getMaHD(), pho.getMaMon(), 1, null);
        Long id = hd.getChiTiet().get(0).getId();
        bepService.capNhatTrangThai(id, TrangThaiBep.DA_XONG);
        assertThrows(LoiNghiepVu.class, () -> bepService.capNhatTrangThai(id, TrangThaiBep.DANG_LAM));
    }

    @Test
    void banDaHuyKhongConMonTrenManHinhBep() {
        goiMonService.huyBan(hoaDon.getMaHD());
        assertFalse(monCuaBanTest().stream().findAny().isPresent());
    }
}
