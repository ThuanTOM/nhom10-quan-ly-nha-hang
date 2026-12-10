package com.nhom10.nhahang.controller;

import java.time.Duration;
import java.time.LocalDateTime;
import java.util.List;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.nhom10.nhahang.auth.YeuCauVaiTro;
import com.nhom10.nhahang.entity.ChiTietHoaDon;
import com.nhom10.nhahang.entity.TrangThaiBep;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.service.BepService;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotNull;

/** KAN-15: API man hinh bep. */
@RestController
@RequestMapping("/api/bep")
@YeuCauVaiTro({ VaiTro.BEP, VaiTro.QUAN_LY })
public class BepController {

    private final BepService bepService;

    public BepController(BepService bepService) {
        this.bepService = bepService;
    }

    @GetMapping("/mon-cho")
    public List<MonBep> monCho() {
        return bepService.monChuaXong().stream().map(MonBep::tu).toList();
    }

    @PutMapping("/mon/{maChiTiet}/trang-thai")
    public MonBep capNhat(@PathVariable Long maChiTiet, @Valid @RequestBody CapNhatRequest req) {
        return MonBep.tu(bepService.capNhatTrangThai(maChiTiet, req.trangThai()));
    }

    public record CapNhatRequest(@NotNull(message = "Thiếu trạng thái mới") TrangThaiBep trangThai) {
    }

    public record MonBep(Long id, Long maHD, String tenBan, String tenMon, int soLuong, String ghiChu,
            TrangThaiBep trangThaiBep, LocalDateTime thoiGianGoi, long phutCho) {
        static MonBep tu(ChiTietHoaDon c) {
            return new MonBep(c.getId(), c.getHoaDon().getMaHD(), c.getHoaDon().getBan().getTenBan(), c.getTenMon(),
                    c.getSoLuong(), c.getGhiChu(), c.getTrangThaiBep(), c.getThoiGianGoi(),
                    Duration.between(c.getThoiGianGoi(), LocalDateTime.now()).toMinutes());
        }
    }
}
