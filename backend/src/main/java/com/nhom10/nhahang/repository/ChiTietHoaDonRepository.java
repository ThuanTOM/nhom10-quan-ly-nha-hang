package com.nhom10.nhahang.repository;

import java.util.Collection;
import java.util.List;

import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;

import com.nhom10.nhahang.entity.ChiTietHoaDon;
import com.nhom10.nhahang.entity.TrangThaiBep;

public interface ChiTietHoaDonRepository extends JpaRepository<ChiTietHoaDon, Long> {

    @Query("select c from ChiTietHoaDon c join fetch c.hoaDon h join fetch h.ban "
            + "where c.trangThaiBep in :trangThai order by c.thoiGianGoi asc, c.id asc")
    List<ChiTietHoaDon> timTheoTrangThaiBep(Collection<TrangThaiBep> trangThai);

    boolean existsByMonAnMaMon(Long maMon);
}
