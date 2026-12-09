package com.nhom10.nhahang.entity;

import java.math.BigDecimal;
import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;

import jakarta.persistence.CascadeType;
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
import jakarta.persistence.OneToMany;
import jakarta.persistence.OrderBy;
import lombok.Getter;
import lombok.NoArgsConstructor;
import lombok.Setter;

@Entity
@Getter
@Setter
@NoArgsConstructor
public class HoaDon {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long maHD;

    @ManyToOne(fetch = FetchType.EAGER, optional = false)
    @JoinColumn(name = "ma_ban")
    private Ban ban;

    @Column(length = 100)
    private String nhanVienMo;

    private LocalDateTime gioVao;

    private LocalDateTime gioRa;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false, length = 20)
    private TrangThaiHoaDon trangThai = TrangThaiHoaDon.DANG_PHUC_VU;

    @OneToMany(mappedBy = "hoaDon", cascade = CascadeType.ALL, orphanRemoval = true, fetch = FetchType.EAGER)
    @OrderBy("id ASC")
    private List<ChiTietHoaDon> chiTiet = new ArrayList<>();

    // ---- Thong tin thanh toan (KAN-16), chi co khi da thanh toan ----
    private int giamGiaPhanTram;
    private BigDecimal tamTinh;
    private BigDecimal tienGiam;
    private BigDecimal tienVat;
    private BigDecimal tongTien;

    @Column(length = 20)
    private String hinhThucThanhToan;

    @Column(length = 100)
    private String thuNgan;

    public HoaDon(Ban ban, String nhanVienMo) {
        this.ban = ban;
        this.nhanVienMo = nhanVienMo;
        this.gioVao = LocalDateTime.now();
    }

    /** Tong tien cac mon da goi (chua giam gia, chua VAT). */
    public BigDecimal tinhTamTinh() {
        return chiTiet.stream()
                .map(ChiTietHoaDon::thanhTien)
                .reduce(BigDecimal.ZERO, BigDecimal::add);
    }
}
