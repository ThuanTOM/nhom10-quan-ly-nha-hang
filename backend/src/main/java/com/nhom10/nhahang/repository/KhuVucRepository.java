package com.nhom10.nhahang.repository;

import org.springframework.data.jpa.repository.JpaRepository;

import com.nhom10.nhahang.entity.KhuVuc;

public interface KhuVucRepository extends JpaRepository<KhuVuc, Long> {
    boolean existsByTenKVIgnoreCase(String tenKV);

    boolean existsByTenKVIgnoreCaseAndMaKVNot(String tenKV, Long maKV);
}
