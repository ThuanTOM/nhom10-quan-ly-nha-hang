package com.nhom10.nhahang.service;

import static org.junit.jupiter.api.Assertions.assertAll;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.when;

import java.math.BigDecimal;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import org.junit.jupiter.params.provider.ValueSource;
import org.springframework.http.HttpStatus;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.Ban;
import com.nhom10.nhahang.entity.ChiTietHoaDon;
import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.MonAn;
import com.nhom10.nhahang.entity.TrangThaiBan;
import com.nhom10.nhahang.entity.TrangThaiBep;
import com.nhom10.nhahang.entity.TrangThaiHoaDon;

/**
 * KAN-30: test khoa hanh vi cua ThanhToanService - moi con so o day la ket qua dang dung,
 * sua cong thuc ma lam doi so thi test phai do. Khong can Spring nen chay nhanh, dung cho thu dot bien (PIT).
 */
class TinhTienKhoaHanhViTest {

    static final Long MA_HD = 1L;

    GoiMonService goiMonService;
    ThanhToanService service;
    HoaDon hoaDon;

    @BeforeEach
    void chuanBi() {
        goiMonService = mock(GoiMonService.class);
        service = new ThanhToanService(goiMonService, 8);
        Ban ban = new Ban("Bàn 5", 4, null);
        ban.setTrangThai(TrangThaiBan.CO_KHACH);
        hoaDon = new HoaDon(ban, "Lê Văn Phục");
        when(goiMonService.layHoaDon(MA_HD)).thenReturn(hoaDon);
        when(goiMonService.layHoaDonDangPhucVu(MA_HD)).thenReturn(hoaDon);
    }

    private void them(String donGia, int soLuong, TrangThaiBep trangThai) {
        ChiTietHoaDon c = new ChiTietHoaDon(hoaDon, new MonAn(null, "Món", new BigDecimal(donGia), true), soLuong, null);
        c.setTrangThaiBep(trangThai);
        hoaDon.getChiTiet().add(c);
    }

    @ParameterizedTest(name = "{0} giam {1}% -> {4}")
    @CsvSource({
            "230000,  0,     0, 18400, 248400",
            "230000, 10, 23000, 16560, 223560",
            "230000, 50, 115000, 9200, 124200", // giam dung muc toi da
            " 33333,  0,     0,  2667,  36000", // 2.666,64 lam tron len
            " 33333,  7,  2333,  2480,  33480", // 2.333,31 lam tron xuong
            "    50,  1,     1,     4,     53", // 0,5 lam tron len (HALF_UP)
            "     0,  0,     0,     0,      0" })
    void bangTinhTien(BigDecimal tamTinh, int giam, BigDecimal tienGiam, BigDecimal vat, BigDecimal tong) {
        assertEquals(new ThanhToanService.BangTinh(tamTinh, giam, tienGiam, 8, vat, tong), service.tinhTien(tamTinh, giam));
    }

    @ParameterizedTest
    @ValueSource(ints = { -1, 51 })
    void giamGiaNgoaiKhoangThiTuChoi(int giam) {
        LoiNghiepVu loi = assertThrows(LoiNghiepVu.class, () -> service.tinhTien(BigDecimal.TEN, giam));
        assertEquals("Giảm giá từ 0 đến 50%", loi.getMessage());
        assertEquals(HttpStatus.BAD_REQUEST, loi.getStatus());
    }

    @Test
    void xemTruocCongDungCacMon() {
        them("55000", 2, TrangThaiBep.CHO_LAM); // xem truoc duoc ca khi bep chua xong
        them("30000", 4, TrangThaiBep.DA_XONG);
        assertEquals(new BigDecimal("248400"), service.xemTruoc(MA_HD, 0).tongTien());
    }

    @Test
    void hoaDonKhongCoMonThi400() {
        LoiNghiepVu loi = assertThrows(LoiNghiepVu.class, () -> service.kiemTraTruocThanhToan(MA_HD, 0));
        assertEquals("Hóa đơn chưa có món nào", loi.getMessage());
        assertEquals(HttpStatus.BAD_REQUEST, loi.getStatus());
    }

    @Test
    void conMonBepChuaXongThi409VaBanVanCoKhach() {
        them("55000", 1, TrangThaiBep.DA_XONG);
        them("30000", 1, TrangThaiBep.DANG_LAM);
        them("30000", 1, TrangThaiBep.CHO_LAM);
        LoiNghiepVu loi = assertThrows(LoiNghiepVu.class, () -> service.thanhToan(MA_HD, 0, "TIEN_MAT", "Thu"));
        assertEquals("Còn 2 món bếp chưa làm xong, chưa thanh toán được", loi.getMessage());
        assertEquals(HttpStatus.CONFLICT, loi.getStatus());
        assertThrows(LoiNghiepVu.class, () -> service.kiemTraTruocThanhToan(MA_HD, 0));
        assertEquals(TrangThaiHoaDon.DANG_PHUC_VU, hoaDon.getTrangThai());
        assertEquals(TrangThaiBan.CO_KHACH, hoaDon.getBan().getTrangThai());
        assertNull(hoaDon.getTongTien());
    }

    @Test
    void kiemTraTruocKhongDoiHoaDon() {
        them("55000", 2, TrangThaiBep.DA_XONG);
        assertEquals(new BigDecimal("106920"), service.kiemTraTruocThanhToan(MA_HD, 10).tongTien());
        assertEquals(TrangThaiHoaDon.DANG_PHUC_VU, hoaDon.getTrangThai());
    }

    @Test
    void hinhThucLaHoacThieuThiTuChoi() {
        them("55000", 1, TrangThaiBep.DA_XONG);
        assertThrows(LoiNghiepVu.class, () -> service.thanhToan(MA_HD, 0, "BITCOIN", "Thu"));
        assertThrows(LoiNghiepVu.class, () -> service.thanhToan(MA_HD, 0, null, "Thu"));
        // VNPAY chi duoc ghi nhan qua VnPayService sau khi kiem chu ky
        assertThrows(LoiNghiepVu.class, () -> service.thanhToan(MA_HD, 0, "VNPAY", "Thu"));
    }

    @Test
    void thanhToanGhiDuThongTinVaTraBan() {
        them("55000", 2, TrangThaiBep.DA_XONG);
        HoaDon hd = service.thanhToan(MA_HD, 10, "THE", "Trần Thị Thu");
        assertAll(
                () -> assertEquals(10, hd.getGiamGiaPhanTram()),
                () -> assertEquals(new BigDecimal("110000"), hd.getTamTinh()),
                () -> assertEquals(new BigDecimal("11000"), hd.getTienGiam()),
                () -> assertEquals(new BigDecimal("7920"), hd.getTienVat()),
                () -> assertEquals(new BigDecimal("106920"), hd.getTongTien()),
                () -> assertEquals("THE", hd.getHinhThucThanhToan()),
                () -> assertEquals("Trần Thị Thu", hd.getThuNgan()),
                () -> assertNotNull(hd.getGioRa()),
                () -> assertEquals(TrangThaiHoaDon.DA_THANH_TOAN, hd.getTrangThai()),
                () -> assertEquals(TrangThaiBan.TRONG, hd.getBan().getTrangThai()));
    }
}
