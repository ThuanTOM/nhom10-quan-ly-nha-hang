package com.nhom10.nhahang.repository;

import java.util.List;
import java.util.Optional;

import org.springframework.data.jpa.repository.JpaRepository;

import com.nhom10.nhahang.entity.NhanVien;

public interface NhanVienRepository extends JpaRepository<NhanVien, Long> {
    Optional<NhanVien> findByTenDangNhap(String tenDangNhap);

    boolean existsByTenDangNhapIgnoreCase(String tenDangNhap);

    List<NhanVien> findAllByOrderByHoatDongDescVaiTroAscHoTenAsc();
}
