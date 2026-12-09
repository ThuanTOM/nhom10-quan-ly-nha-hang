package com.nhom10.nhahang.auth;

import java.time.Instant;

import com.nhom10.nhahang.entity.VaiTro;

/** Thong tin nguoi dang dang nhap, gan vao request sau khi kiem tra token. */
public record PhienDangNhap(Long maNV, String tenDangNhap, String hoTen, VaiTro vaiTro, Instant hetHan) {

    public PhienDangNhap giaHan(Instant hetHanMoi) {
        return new PhienDangNhap(maNV, tenDangNhap, hoTen, vaiTro, hetHanMoi);
    }
}
