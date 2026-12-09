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
import com.nhom10.nhahang.repository.MonAnRepository;

/** KAN-14: mo ban, goi mon, xoa mon theo tieu chi nghiem thu. */
@SpringBootTest
@Transactional
class GoiMonServiceTest {

    @Autowired
    GoiMonService goiMonService;

    @Autowired
    BanService banService;

    @Autowired
    MonAnRepository monAnRepository;

    Ban ban;
    MonAn pho;
    MonAn traDa;

    @BeforeEach
    void chuanBi() {
        KhuVuc kv = banService.themKhuVuc("KV test gọi món");
        ban = banService.themBan("Bàn T1", 4, kv.getMaKV());
        pho = monAnRepository.save(new MonAn(null, "Phở test", new BigDecimal("55000"), true));
        traDa = monAnRepository.save(new MonAn(null, "Trà đá test", new BigDecimal("5000"), true));
    }

    @Test
    void moBanThiBanChuyenSangCoKhach() {
        goiMonService.moBan(ban.getMaBan(), "Lê Văn Phục");
        assertEquals(TrangThaiBan.CO_KHACH, banService.layBan(ban.getMaBan()).getTrangThai());
    }

    @Test
    void khongMoBanDangCoKhach() {
        goiMonService.moBan(ban.getMaBan(), "A");
        assertThrows(LoiNghiepVu.class, () -> goiMonService.moBan(ban.getMaBan(), "B"));
    }

    @Test
    void goiMonThiTinhTamTinhVaMonChoBepLam() {
        HoaDon hd = goiMonService.moBan(ban.getMaBan(), "A");
        goiMonService.themMon(hd.getMaHD(), pho.getMaMon(), 2, "ít hành");
        hd = goiMonService.themMon(hd.getMaHD(), traDa.getMaMon(), 1, null);
        assertEquals(0, new BigDecimal("115000").compareTo(hd.tinhTamTinh()));
        assertEquals(TrangThaiBep.CHO_LAM, hd.getChiTiet().get(0).getTrangThaiBep());
        assertEquals("ít hành", hd.getChiTiet().get(0).getGhiChu());
    }

    @Test
    void khongGoiMonDaNgungBan() {
        MonAn ngung = monAnRepository.save(new MonAn(null, "Món ngừng", new BigDecimal("10000"), false));
        HoaDon hd = goiMonService.moBan(ban.getMaBan(), "A");
        assertThrows(LoiNghiepVu.class, () -> goiMonService.themMon(hd.getMaHD(), ngung.getMaMon(), 1, null));
    }

    @Test
    void khongXoaMonBepDangLam() {
        HoaDon hd = goiMonService.moBan(ban.getMaBan(), "A");
        hd = goiMonService.themMon(hd.getMaHD(), pho.getMaMon(), 1, null);
        hd.getChiTiet().get(0).setTrangThaiBep(TrangThaiBep.DANG_LAM);
        Long maHD = hd.getMaHD();
        Long ct = hd.getChiTiet().get(0).getId();
        assertThrows(LoiNghiepVu.class, () -> goiMonService.xoaMon(maHD, ct));
    }

    @Test
    void xoaDuocMonChuaLam() {
        HoaDon hd = goiMonService.moBan(ban.getMaBan(), "A");
        hd = goiMonService.themMon(hd.getMaHD(), pho.getMaMon(), 1, null);
        hd = goiMonService.xoaMon(hd.getMaHD(), hd.getChiTiet().get(0).getId());
        assertEquals(0, hd.getChiTiet().size());
    }

    @Test
    void huyBanChiKhiChuaGoiMon() {
        HoaDon hd = goiMonService.moBan(ban.getMaBan(), "A");
        goiMonService.themMon(hd.getMaHD(), pho.getMaMon(), 1, null);
        Long maHD = hd.getMaHD();
        assertThrows(LoiNghiepVu.class, () -> goiMonService.huyBan(maHD));

        Ban ban2 = banService.themBan("Bàn T2", 2, ban.getKhuVuc().getMaKV());
        HoaDon hd2 = goiMonService.moBan(ban2.getMaBan(), "A");
        goiMonService.huyBan(hd2.getMaHD());
        assertEquals(TrangThaiBan.TRONG, banService.layBan(ban2.getMaBan()).getTrangThai());
    }
}
