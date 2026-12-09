package com.nhom10.nhahang.controller;

import java.math.BigDecimal;
import java.util.List;

import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestAttribute;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.nhom10.nhahang.auth.AuthInterceptor;
import com.nhom10.nhahang.auth.PhienDangNhap;
import com.nhom10.nhahang.auth.YeuCauVaiTro;
import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.TrangThaiBan;
import com.nhom10.nhahang.entity.TrangThaiBep;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.service.GoiMonService;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.Size;

/** KAN-14: so do ban va goi mon. */
@RestController
@RequestMapping("/api")
@YeuCauVaiTro({ VaiTro.QUAN_LY, VaiTro.PHUC_VU, VaiTro.THU_NGAN })
public class GoiMonController {

    private final GoiMonService goiMonService;

    public GoiMonController(GoiMonService goiMonService) {
        this.goiMonService = goiMonService;
    }

    @GetMapping("/so-do-ban")
    public List<OBan> soDoBan() {
        return goiMonService.soDoBan().stream().map(OBan::tu).toList();
    }

    @PostMapping("/ban/{maBan}/mo-ban")
    public HoaDonDto moBan(@PathVariable Long maBan,
            @RequestAttribute(AuthInterceptor.THUOC_TINH_PHIEN) PhienDangNhap phien) {
        return HoaDonDto.tu(goiMonService.moBan(maBan, phien.hoTen()));
    }

    @GetMapping("/hoa-don/{maHD}")
    public HoaDonDto hoaDon(@PathVariable Long maHD) {
        return HoaDonDto.tu(goiMonService.layHoaDon(maHD));
    }

    @PostMapping("/hoa-don/{maHD}/mon")
    public HoaDonDto themMon(@PathVariable Long maHD, @Valid @RequestBody ThemMonRequest req) {
        return HoaDonDto.tu(goiMonService.themMon(maHD, req.maMon(), req.soLuong(), req.ghiChu()));
    }

    @DeleteMapping("/hoa-don/{maHD}/mon/{maChiTiet}")
    public HoaDonDto xoaMon(@PathVariable Long maHD, @PathVariable Long maChiTiet) {
        return HoaDonDto.tu(goiMonService.xoaMon(maHD, maChiTiet));
    }

    @DeleteMapping("/hoa-don/{maHD}")
    public void huyBan(@PathVariable Long maHD) {
        goiMonService.huyBan(maHD);
    }

    public record ThemMonRequest(@NotNull(message = "Vui lòng chọn món") Long maMon, int soLuong,
            @Size(max = 200, message = "Ghi chú tối đa 200 ký tự") String ghiChu) {
    }

    /** Mot o ban tren so do. */
    public record OBan(Long maBan, String tenBan, int soGhe, Long maKV, String tenKV, TrangThaiBan trangThai,
            Long maHD, BigDecimal tamTinh, long soMonChuaXong) {
        static OBan tu(GoiMonService.BanTrenSoDo x) {
            HoaDon h = x.hoaDon();
            return new OBan(x.ban().getMaBan(), x.ban().getTenBan(), x.ban().getSoGhe(),
                    x.ban().getKhuVuc().getMaKV(), x.ban().getKhuVuc().getTenKV(), x.ban().getTrangThai(),
                    h == null ? null : h.getMaHD(), h == null ? null : h.tinhTamTinh(),
                    h == null ? 0 : h.getChiTiet().stream().filter(c -> c.getTrangThaiBep() != TrangThaiBep.DA_XONG).count());
        }
    }
}
