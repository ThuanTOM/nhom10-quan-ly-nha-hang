package com.nhom10.nhahang.repository;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Optional;

import org.springframework.data.jpa.repository.JpaRepository;

import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.TrangThaiHoaDon;

public interface HoaDonRepository extends JpaRepository<HoaDon, Long> {
    Optional<HoaDon> findFirstByBanMaBanAndTrangThai(Long maBan, TrangThaiHoaDon trangThai);

    List<HoaDon> findByTrangThai(TrangThaiHoaDon trangThai);

    List<HoaDon> findByTrangThaiAndGioRaBetweenOrderByGioRaAsc(TrangThaiHoaDon trangThai, LocalDateTime tu,
            LocalDateTime den);
}
