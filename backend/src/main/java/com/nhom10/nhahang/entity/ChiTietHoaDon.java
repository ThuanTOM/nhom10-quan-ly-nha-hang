package com.nhom10.nhahang.entity;

import java.math.BigDecimal;
import java.time.LocalDateTime;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

/** Mot dong mon trong hoa don. Luu lai ten mon va don gia tai thoi diem goi. */
@Entity
@Getter
@Setter
@NoArgsConstructor
public class ChiTietHoaDon {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.LAZY, optional = false)
    @JoinColumn(name = "ma_hd")
    private HoaDon hoaDon;

    @ManyToOne(fetch = FetchType.EAGER, optional = false)
    @JoinColumn(name = "ma_mon")
    private MonAn monAn;

    @Column(nullable = false, length = 100)
    private String tenMon;

    private int soLuong;

    @Column(nullable = false)
    private BigDecimal donGia;

    @Column(length = 200)
    private String ghiChu;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false, length = 20)
    private TrangThaiBep trangThaiBep = TrangThaiBep.CHO_LAM;

    private LocalDateTime thoiGianGoi;

    public ChiTietHoaDon(HoaDon hoaDon, MonAn monAn, int soLuong, String ghiChu) {
        this.hoaDon = hoaDon;
        this.monAn = monAn;
        this.tenMon = monAn.getTenMon();
        this.donGia = monAn.getDonGia();
        this.soLuong = soLuong;
        this.ghiChu = ghiChu;
        this.thoiGianGoi = LocalDateTime.now();
    }

    public BigDecimal thanhTien() {
        return donGia.multiply(BigDecimal.valueOf(soLuong));
    }
}
