package com.nhom10.nhahang.entity;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import lombok.Data;
import lombok.NoArgsConstructor;

@Entity
@Data
@NoArgsConstructor
public class NhanVien {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long maNV;

    @Column(nullable = false, unique = true, length = 50)
    private String tenDangNhap;

    /** Mat khau da bam bang BCrypt, khong bao gio tra ra API. */
    @Column(nullable = false)
    private String matKhauHash;

    @Column(nullable = false, length = 100)
    private String hoTen;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false, length = 20)
    private VaiTro vaiTro;

    private boolean hoatDong = true;

    public NhanVien(String tenDangNhap, String matKhauHash, String hoTen, VaiTro vaiTro) {
        this.tenDangNhap = tenDangNhap;
        this.matKhauHash = matKhauHash;
        this.hoTen = hoTen;
        this.vaiTro = vaiTro;
    }
}
