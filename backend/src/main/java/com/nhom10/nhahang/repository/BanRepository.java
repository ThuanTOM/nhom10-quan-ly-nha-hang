package com.nhom10.nhahang.repository;

import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;

import com.nhom10.nhahang.entity.Ban;

public interface BanRepository extends JpaRepository<Ban, Long> {
    List<Ban> findAllByOrderByKhuVucMaKVAscMaBanAsc();

    List<Ban> findByKhuVucMaKVOrderByMaBanAsc(Long maKV);

    long countByKhuVucMaKV(Long maKV);

    boolean existsByKhuVucMaKVAndTenBanIgnoreCase(Long maKV, String tenBan);

    boolean existsByKhuVucMaKVAndTenBanIgnoreCaseAndMaBanNot(Long maKV, String tenBan, Long maBan);
}
