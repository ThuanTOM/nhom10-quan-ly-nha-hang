package com.nhom10.nhahang.controller;

import java.util.List;

import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.nhom10.nhahang.auth.YeuCauVaiTro;
import com.nhom10.nhahang.entity.Ban;
import com.nhom10.nhahang.entity.KhuVuc;
import com.nhom10.nhahang.entity.TrangThaiBan;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.service.BanService;

import jakarta.validation.Valid;
import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;

/** KAN-13: API quan ly khu vuc va ban. Moi vai tro duoc xem, chi Quan ly duoc sua. */
@RestController
@RequestMapping("/api")
public class BanController {

    private final BanService banService;

    public BanController(BanService banService) {
        this.banService = banService;
    }

    @GetMapping("/khu-vuc")
    public List<KhuVuc> dsKhuVuc() {
        return banService.dsKhuVuc();
    }

    @PostMapping("/khu-vuc")
    @YeuCauVaiTro(VaiTro.QUAN_LY)
    public KhuVuc themKhuVuc(@Valid @RequestBody KhuVucRequest req) {
        return banService.themKhuVuc(req.tenKV());
    }

    @PutMapping("/khu-vuc/{maKV}")
    @YeuCauVaiTro(VaiTro.QUAN_LY)
    public KhuVuc suaKhuVuc(@PathVariable Long maKV, @Valid @RequestBody KhuVucRequest req) {
        return banService.suaKhuVuc(maKV, req.tenKV());
    }

    @DeleteMapping("/khu-vuc/{maKV}")
    @YeuCauVaiTro(VaiTro.QUAN_LY)
    public void xoaKhuVuc(@PathVariable Long maKV) {
        banService.xoaKhuVuc(maKV);
    }

    @GetMapping("/ban")
    public List<BanDto> dsBan(@RequestParam(required = false) Long maKV) {
        return banService.dsBan(maKV).stream().map(BanDto::tu).toList();
    }

    @PostMapping("/ban")
    @YeuCauVaiTro(VaiTro.QUAN_LY)
    public BanDto themBan(@Valid @RequestBody BanRequest req) {
        return BanDto.tu(banService.themBan(req.tenBan(), req.soGhe(), req.maKV()));
    }

    @PutMapping("/ban/{maBan}")
    @YeuCauVaiTro(VaiTro.QUAN_LY)
    public BanDto suaBan(@PathVariable Long maBan, @Valid @RequestBody BanRequest req) {
        return BanDto.tu(banService.suaBan(maBan, req.tenBan(), req.soGhe(), req.maKV()));
    }

    @DeleteMapping("/ban/{maBan}")
    @YeuCauVaiTro(VaiTro.QUAN_LY)
    public void xoaBan(@PathVariable Long maBan) {
        banService.xoaBan(maBan);
    }

    public record KhuVucRequest(
            @NotBlank(message = "Vui lòng nhập tên khu vực") @Size(max = 50, message = "Tên khu vực tối đa 50 ký tự") String tenKV) {
    }

    public record BanRequest(
            @NotBlank(message = "Vui lòng nhập tên bàn") @Size(max = 30, message = "Tên bàn tối đa 30 ký tự") String tenBan,
            @Min(value = 1, message = "Số ghế từ 1 đến 20") @Max(value = 20, message = "Số ghế từ 1 đến 20") int soGhe,
            @NotNull(message = "Vui lòng chọn khu vực") Long maKV) {
    }

    public record BanDto(Long maBan, String tenBan, int soGhe, Long maKV, String tenKV, TrangThaiBan trangThai) {
        public static BanDto tu(Ban b) {
            return new BanDto(b.getMaBan(), b.getTenBan(), b.getSoGhe(), b.getKhuVuc().getMaKV(),
                    b.getKhuVuc().getTenKV(), b.getTrangThai());
        }
    }
}
