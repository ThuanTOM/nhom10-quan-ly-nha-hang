package com.nhom10.nhahang.service;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.http.HttpStatus;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.auth.AuthService;
import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.NhanVien;
import com.nhom10.nhahang.entity.VaiTro;

/** KAN-19: quan ly nhan vien va tai khoan. */
@SpringBootTest
@Transactional
class NhanVienServiceTest {

    @Autowired
    NhanVienService nhanVienService;

    @Autowired
    AuthService authService;

    @Test
    void taoTaiKhoanThiDangNhapDuocVaMatKhauDaBam() {
        NhanVien nv = nhanVienService.them("  NV.Moi_01 ", "matkhau1", "Trần  Văn  Mới", VaiTro.PHUC_VU);
        assertEquals("nv.moi_01", nv.getTenDangNhap());
        assertEquals("Trần Văn Mới", nv.getHoTen());
        assertNotEquals("matkhau1", nv.getMatKhauHash());
        assertTrue(nv.getMatKhauHash().startsWith("$2"));
        assertEquals(VaiTro.PHUC_VU, authService.dangNhap("nv.moi_01", "matkhau1").phien().vaiTro());
    }

    @Test
    void tenDangNhapPhaiHopLeVaKhongTrung() {
        assertThrows(LoiNghiepVu.class, () -> nhanVienService.them("ab", "123456", "A", VaiTro.BEP));
        assertThrows(LoiNghiepVu.class, () -> nhanVienService.them("có dấu", "123456", "A", VaiTro.BEP));
        assertThrows(LoiNghiepVu.class, () -> nhanVienService.them("PHUCVU", "123456", "A", VaiTro.BEP));
        assertThrows(LoiNghiepVu.class, () -> nhanVienService.them("nv_ngan", "12345", "A", VaiTro.BEP));
    }

    @Test
    void khoaTaiKhoanThiMatPhienVaKhongDangNhapLaiDuoc() {
        NhanVien nv = nhanVienService.them("nv_bi_khoa", "123456", "Người Bị Khóa", VaiTro.THU_NGAN);
        String token = authService.dangNhap("nv_bi_khoa", "123456").token();

        nhanVienService.sua(nv.getMaNV(), nv.getHoTen(), nv.getVaiTro(), false, -1L);

        assertTrue(authService.layPhien(token).isEmpty());
        LoiNghiepVu loi = assertThrows(LoiNghiepVu.class, () -> authService.dangNhap("nv_bi_khoa", "123456"));
        assertEquals(HttpStatus.FORBIDDEN, loi.getStatus());
    }

    @Test
    void doiVaiTroThiPhaiDangNhapLai() {
        NhanVien nv = nhanVienService.them("nv_doi_vt", "123456", "Đổi Vai Trò", VaiTro.PHUC_VU);
        String token = authService.dangNhap("nv_doi_vt", "123456").token();
        nhanVienService.sua(nv.getMaNV(), nv.getHoTen(), VaiTro.THU_NGAN, true, -1L);
        assertTrue(authService.layPhien(token).isEmpty());
        assertEquals(VaiTro.THU_NGAN, authService.dangNhap("nv_doi_vt", "123456").phien().vaiTro());
    }

    @Test
    void quanLyKhongTuKhoaHoacTuDoiVaiTro() {
        NhanVien ql = nhanVienService.them("ql_test", "123456", "Quản Lý Test", VaiTro.QUAN_LY);
        Long ma = ql.getMaNV();
        assertThrows(LoiNghiepVu.class, () -> nhanVienService.sua(ma, ql.getHoTen(), VaiTro.QUAN_LY, false, ma));
        assertThrows(LoiNghiepVu.class, () -> nhanVienService.sua(ma, ql.getHoTen(), VaiTro.BEP, true, ma));
        assertDoesNotThrow(() -> nhanVienService.sua(ma, "Tên Mới", VaiTro.QUAN_LY, true, ma));
    }

    @Test
    void datLaiMatKhauThiMatKhauCuHetDung() {
        NhanVien nv = nhanVienService.them("nv_quen_mk", "matkhaucu", "Quên Mật Khẩu", VaiTro.BEP);
        String token = authService.dangNhap("nv_quen_mk", "matkhaucu").token();
        nhanVienService.datLaiMatKhau(nv.getMaNV(), "matkhaumoi");
        assertTrue(authService.layPhien(token).isEmpty());
        assertThrows(LoiNghiepVu.class, () -> authService.dangNhap("nv_quen_mk", "matkhaucu"));
        assertDoesNotThrow(() -> authService.dangNhap("nv_quen_mk", "matkhaumoi"));
    }
}
