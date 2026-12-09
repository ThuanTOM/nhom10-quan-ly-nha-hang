package com.nhom10.nhahang.service;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.HttpStatus;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.Ban;
import com.nhom10.nhahang.entity.KhuVuc;
import com.nhom10.nhahang.entity.TrangThaiBan;
import com.nhom10.nhahang.repository.BanRepository;

/** KAN-13: quy tac quan ly ban va khu vuc. Moi test chay trong giao dich rieng va tu rollback. */
@SpringBootTest
@Transactional
class BanServiceTest {

    @Autowired
    BanService banService;

    @Autowired
    BanRepository banRepository;

    @Test
    void themBanVaoKhuVucMoi() {
        KhuVuc kv = banService.themKhuVuc("Tầng 2");
        Ban ban = banService.themBan("Bàn 21", 4, kv.getMaKV());
        assertEquals(TrangThaiBan.TRONG, ban.getTrangThai());
        assertEquals(1, banService.dsBan(kv.getMaKV()).size());
    }

    @Test
    void khongChoTrungTenBanTrongCungKhuVuc() {
        KhuVuc kv = banService.themKhuVuc("Tầng 3");
        banService.themBan("Bàn A", 4, kv.getMaKV());
        assertThrows(LoiNghiepVu.class, () -> banService.themBan("bàn a", 2, kv.getMaKV()));
    }

    @Test
    void khongChoTrungTenKhuVuc() {
        banService.themKhuVuc("Ban công");
        assertThrows(LoiNghiepVu.class, () -> banService.themKhuVuc("ban công"));
    }

    @Test
    void khongXoaBanDangCoKhach() {
        KhuVuc kv = banService.themKhuVuc("Tầng 4");
        Ban ban = banService.themBan("Bàn 41", 4, kv.getMaKV());
        ban.setTrangThai(TrangThaiBan.CO_KHACH);
        banRepository.save(ban);
        LoiNghiepVu loi = assertThrows(LoiNghiepVu.class, () -> banService.xoaBan(ban.getMaBan()));
        assertEquals(HttpStatus.CONFLICT, loi.getStatus());
    }

    @Test
    void khongXoaKhuVucConBan() {
        KhuVuc kv = banService.themKhuVuc("Tầng 5");
        Ban ban = banService.themBan("Bàn 51", 4, kv.getMaKV());
        assertThrows(LoiNghiepVu.class, () -> banService.xoaKhuVuc(kv.getMaKV()));
        banService.xoaBan(ban.getMaBan());
        banService.xoaKhuVuc(kv.getMaKV());
        assertFalse(banService.dsKhuVuc().stream().anyMatch(k -> k.getTenKV().equals("Tầng 5")));
    }
}
