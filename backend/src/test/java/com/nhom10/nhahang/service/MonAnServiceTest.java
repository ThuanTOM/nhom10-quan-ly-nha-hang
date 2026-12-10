package com.nhom10.nhahang.service;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.math.BigDecimal;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.Ban;
import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.KhuVuc;
import com.nhom10.nhahang.entity.MonAn;
import com.nhom10.nhahang.repository.MonAnRepository;

/** KAN-18: quan ly thuc don. */
@SpringBootTest
@Transactional
class MonAnServiceTest {

    @Autowired
    MonAnService monAnService;

    @Autowired
    MonAnRepository monAnRepository;

    @Autowired
    GoiMonService goiMonService;

    @Autowired
    BanService banService;

    @Test
    void themMonMoiThiHienTrongDanhSachConBan() {
        MonAn mon = monAnService.them("  Gỏi   cuốn ", new BigDecimal("45000"), true);
        assertEquals("Gỏi cuốn", mon.getTenMon());
        assertTrue(monAnService.dsConBan().stream().anyMatch(m -> m.getMaMon().equals(mon.getMaMon())));
    }

    @Test
    void khongChoTrungTenKhongPhanBietHoaThuong() {
        monAnService.them("Chả giò TM", new BigDecimal("40000"), true);
        assertThrows(LoiNghiepVu.class, () -> monAnService.them("chả GIÒ tm", new BigDecimal("40000"), true));
    }

    @Test
    void donGiaPhaiHopLe() {
        assertThrows(LoiNghiepVu.class, () -> monAnService.them("Món giá 0", BigDecimal.ZERO, true));
        assertThrows(LoiNghiepVu.class, () -> monAnService.them("Món giá lẻ", new BigDecimal("1000.5"), true));
        assertThrows(LoiNghiepVu.class, () -> monAnService.them("Món quá đắt", new BigDecimal("10000001"), true));
    }

    @Test
    void ngungBanThiKhongGoiDuocNua() {
        MonAn mon = monAnService.them("Món sắp ngừng", new BigDecimal("30000"), true);
        monAnService.sua(mon.getMaMon(), mon.getTenMon(), mon.getDonGia(), false);
        assertFalse(monAnService.dsConBan().stream().anyMatch(m -> m.getMaMon().equals(mon.getMaMon())));

        KhuVuc kv = banService.themKhuVuc("KV test thực đơn");
        Ban ban = banService.themBan("Bàn TD1", 2, kv.getMaKV());
        HoaDon hd = goiMonService.moBan(ban.getMaBan(), "A");
        assertThrows(LoiNghiepVu.class, () -> goiMonService.themMon(hd.getMaHD(), mon.getMaMon(), 1, null));
    }

    @Test
    void doiGiaKhongLamDoiGiaMonDaGoi() {
        MonAn mon = monAnService.them("Bò lúc lắc TM", new BigDecimal("120000"), true);
        KhuVuc kv = banService.themKhuVuc("KV test đổi giá");
        Ban ban = banService.themBan("Bàn TD2", 4, kv.getMaKV());
        HoaDon hd = goiMonService.moBan(ban.getMaBan(), "A");
        goiMonService.themMon(hd.getMaHD(), mon.getMaMon(), 1, null);

        monAnService.sua(mon.getMaMon(), mon.getTenMon(), new BigDecimal("150000"), true);
        HoaDon sau = goiMonService.layHoaDon(hd.getMaHD());
        assertEquals(0, new BigDecimal("120000").compareTo(sau.getChiTiet().get(0).getDonGia()));
    }

    @Test
    void monDaGoiThiChiChuyenNgungBanConMonChuaGoiThiXoaHan() {
        MonAn moi = monAnService.them("Món chưa ai gọi", new BigDecimal("20000"), true);
        assertTrue(monAnService.xoa(moi.getMaMon()));
        assertFalse(monAnRepository.existsById(moi.getMaMon()));

        MonAn daGoi = monAnService.them("Món đã có khách gọi", new BigDecimal("20000"), true);
        KhuVuc kv = banService.themKhuVuc("KV test xóa món");
        Ban ban = banService.themBan("Bàn TD3", 2, kv.getMaKV());
        HoaDon hd = goiMonService.moBan(ban.getMaBan(), "A");
        goiMonService.themMon(hd.getMaHD(), daGoi.getMaMon(), 1, null);

        assertFalse(monAnService.xoa(daGoi.getMaMon()));
        assertFalse(monAnRepository.findById(daGoi.getMaMon()).orElseThrow().isConBan());
    }
}
