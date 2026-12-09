package com.nhom10.nhahang.auth;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.HttpStatus;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.config.DuLieuMau;
import com.nhom10.nhahang.entity.NhanVien;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.repository.NhanVienRepository;

/** KAN-11: kiem tra cac tieu chi nghiem thu cua chuc nang dang nhap. */
@SpringBootTest
class AuthServiceTest {

    @Autowired
    AuthService authService;

    @Autowired
    NhanVienRepository nhanVienRepository;

    @Test
    void dangNhapDungThiNhanTokenVaVaiTro() {
        var kq = authService.dangNhap("phucvu", DuLieuMau.MAT_KHAU_MAU);
        assertEquals(VaiTro.PHUC_VU, kq.phien().vaiTro());
        assertTrue(authService.layPhien(kq.token()).isPresent());
    }

    @Test
    void saiMatKhauThiBaoLoiKhongVaoDuoc() {
        LoiNghiepVu loi = assertThrows(LoiNghiepVu.class, () -> authService.dangNhap("phucvu", "sai"));
        assertEquals(HttpStatus.UNAUTHORIZED, loi.getStatus());
    }

    @Test
    void taiKhoanBiKhoaThiKhongDangNhapDuoc() {
        NhanVien nv = nhanVienRepository.findByTenDangNhap("bep").orElseThrow();
        nv.setHoatDong(false);
        nhanVienRepository.save(nv);
        try {
            LoiNghiepVu loi = assertThrows(LoiNghiepVu.class,
                    () -> authService.dangNhap("bep", DuLieuMau.MAT_KHAU_MAU));
            assertEquals(HttpStatus.FORBIDDEN, loi.getStatus());
        } finally {
            nv.setHoatDong(true);
            nhanVienRepository.save(nv);
        }
    }

    @Test
    void dangXuatThiTokenHetHieuLuc() {
        var kq = authService.dangNhap("quanly", DuLieuMau.MAT_KHAU_MAU);
        authService.dangXuat(kq.token());
        assertFalse(authService.layPhien(kq.token()).isPresent());
    }
}
