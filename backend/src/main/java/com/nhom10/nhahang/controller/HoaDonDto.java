package com.nhom10.nhahang.controller;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.List;

import com.nhom10.nhahang.entity.ChiTietHoaDon;
import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.TrangThaiBep;
import com.nhom10.nhahang.entity.TrangThaiHoaDon;

/** Hoa don tra ve cho giao dien (khong lo entity ra ngoai). */
public record HoaDonDto(Long maHD, Long maBan, String tenBan, String nhanVienMo, LocalDateTime gioVao,
        LocalDateTime gioRa, TrangThaiHoaDon trangThai, BigDecimal tamTinh, List<Dong> chiTiet,
        int giamGiaPhanTram, BigDecimal tienGiam, BigDecimal tienVat, BigDecimal tongTien,
        String hinhThucThanhToan, String thuNgan) {

    public record Dong(Long id, Long maMon, String tenMon, int soLuong, BigDecimal donGia, BigDecimal thanhTien,
            String ghiChu, TrangThaiBep trangThaiBep) {
        static Dong tu(ChiTietHoaDon c) {
            return new Dong(c.getId(), c.getMonAn().getMaMon(), c.getTenMon(), c.getSoLuong(), c.getDonGia(),
                    c.thanhTien(), c.getGhiChu(), c.getTrangThaiBep());
        }
    }

    public static HoaDonDto tu(HoaDon h) {
        return new HoaDonDto(h.getMaHD(), h.getBan().getMaBan(), h.getBan().getTenBan(), h.getNhanVienMo(),
                h.getGioVao(), h.getGioRa(), h.getTrangThai(), h.tinhTamTinh(),
                h.getChiTiet().stream().map(Dong::tu).toList(), h.getGiamGiaPhanTram(), h.getTienGiam(),
                h.getTienVat(), h.getTongTien(), h.getHinhThucThanhToan(), h.getThuNgan());
    }
}
