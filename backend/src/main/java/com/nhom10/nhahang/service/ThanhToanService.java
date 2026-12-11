package com.nhom10.nhahang.service;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.LocalDateTime;
import java.util.Optional;
import java.util.Set;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.TrangThaiBan;
import com.nhom10.nhahang.entity.TrangThaiBep;
import com.nhom10.nhahang.entity.TrangThaiHoaDon;

/**
 * KAN-16: tinh tien va thanh toan hoa don.
 * Tong tien = tam tinh - giam gia + VAT (VAT tinh tren so tien sau giam), lam tron den dong.
 */
@Service
@Transactional
public class ThanhToanService {

    public static final int GIAM_GIA_TOI_DA = 50;
    public static final Set<String> HINH_THUC = Set.of("TIEN_MAT", "CHUYEN_KHOAN", "THE");

    private final GoiMonService goiMonService;
    private final int vatPhanTram;

    public ThanhToanService(GoiMonService goiMonService, @Value("${nhahang.vat-phan-tram:8}") int vatPhanTram) {
        this.goiMonService = goiMonService;
        this.vatPhanTram = vatPhanTram;
    }

    public BangTinh tinhTien(BigDecimal tamTinh, int giamGiaPhanTram) {
        if (giamGiaPhanTram < 0 || giamGiaPhanTram > GIAM_GIA_TOI_DA) {
            throw LoiNghiepVu.khongHopLe("Giảm giá từ 0 đến " + GIAM_GIA_TOI_DA + "%");
        }
        BigDecimal tienGiam = phanTram(tamTinh, giamGiaPhanTram);
        BigDecimal tienVat = phanTram(tamTinh.subtract(tienGiam), vatPhanTram);
        BigDecimal tong = tamTinh.subtract(tienGiam).add(tienVat);
        return new BangTinh(tamTinh, giamGiaPhanTram, tienGiam, vatPhanTram, tienVat, tong);
    }

    @Transactional(readOnly = true)
    public BangTinh xemTruoc(Long maHD, int giamGiaPhanTram) {
        return tinhTien(goiMonService.layHoaDon(maHD).tinhTamTinh(), giamGiaPhanTram);
    }

    /** Thanh toan tai quay (tien mat / chuyen khoan / the). VNPay di qua VnPayService. */
    public HoaDon thanhToan(Long maHD, int giamGiaPhanTram, String hinhThuc, String thuNgan) {
        if (hinhThuc == null || !HINH_THUC.contains(hinhThuc)) {
            throw LoiNghiepVu.khongHopLe("Hình thức thanh toán không hợp lệ");
        }
        return ghiNhan(maHD, giamGiaPhanTram, hinhThuc, thuNgan);
    }

    /** Kiem tra hoa don thanh toan duoc chua va tra ve bang tinh (dung truoc khi chuyen sang VNPay). */
    public BangTinh kiemTraTruocThanhToan(Long maHD, int giamGiaPhanTram) {
        HoaDon hd = goiMonService.layHoaDonDangPhucVu(maHD);
        kiemTra(hd);
        return tinhTien(hd.tinhTamTinh(), giamGiaPhanTram);
    }

    /** Ghi nhan hoa don da thanh toan; hinhThuc da duoc noi goi kiem tra. */
    HoaDon ghiNhan(Long maHD, int giamGiaPhanTram, String hinhThuc, String thuNgan) {
        HoaDon hd = goiMonService.layHoaDonDangPhucVu(maHD);
        kiemTra(hd);
        BangTinh bt = tinhTien(hd.tinhTamTinh(), giamGiaPhanTram);
        hd.setGiamGiaPhanTram(giamGiaPhanTram);
        hd.setTamTinh(bt.tamTinh());
        hd.setTienGiam(bt.tienGiam());
        hd.setTienVat(bt.tienVat());
        hd.setTongTien(bt.tongTien());
        hd.setHinhThucThanhToan(hinhThuc);
        hd.setThuNgan(thuNgan);
        hd.setGioRa(LocalDateTime.now());
        hd.setTrangThai(TrangThaiHoaDon.DA_THANH_TOAN);
        hd.getBan().setTrangThai(TrangThaiBan.TRONG);
        return hd;
    }

    private static void kiemTra(HoaDon hd) {
        vanDeTruocThanhToan(hd).ifPresent(vanDe -> {
            throw new LoiNghiepVu(hd.getChiTiet().isEmpty() ? HttpStatus.BAD_REQUEST : HttpStatus.CONFLICT, vanDe);
        });
    }

    /** Ly do hoa don (dang phuc vu) chua thanh toan duoc; rong neu thanh toan duoc. Khong nem loi. */
    static Optional<String> vanDeTruocThanhToan(HoaDon hd) {
        if (hd.getChiTiet().isEmpty()) {
            return Optional.of("Hóa đơn chưa có món nào");
        }
        long chuaXong = hd.getChiTiet().stream().filter(c -> c.getTrangThaiBep() != TrangThaiBep.DA_XONG).count();
        if (chuaXong > 0) {
            return Optional.of("Còn " + chuaXong + " món bếp chưa làm xong, chưa thanh toán được");
        }
        return Optional.empty();
    }

    private static BigDecimal phanTram(BigDecimal soTien, int phanTram) {
        return soTien.multiply(BigDecimal.valueOf(phanTram))
                .divide(BigDecimal.valueOf(100), 0, RoundingMode.HALF_UP);
    }

    public record BangTinh(BigDecimal tamTinh, int giamGiaPhanTram, BigDecimal tienGiam, int vatPhanTram,
            BigDecimal tienVat, BigDecimal tongTien) {
    }
}
