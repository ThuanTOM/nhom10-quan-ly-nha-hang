package com.nhom10.nhahang.controller;

import java.util.List;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestAttribute;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.nhom10.nhahang.auth.AuthInterceptor;
import com.nhom10.nhahang.auth.PhienDangNhap;
import com.nhom10.nhahang.auth.YeuCauVaiTro;
import com.nhom10.nhahang.entity.NhanVien;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.service.NhanVienService;

/** KAN-19: quan ly nhan vien. Chi Quan ly; khong bao gio tra mat khau / ham bam. */
@RestController
@RequestMapping("/api/nhan-vien")
@YeuCauVaiTro(VaiTro.QUAN_LY)
public class NhanVienController {

    private final NhanVienService nhanVienService;

    public NhanVienController(NhanVienService nhanVienService) {
        this.nhanVienService = nhanVienService;
    }

    @GetMapping
    public List<NhanVienDto> ds() {
        return nhanVienService.ds().stream().map(NhanVienDto::tu).toList();
    }

    @PostMapping
    public NhanVienDto them(@RequestBody ThemRequest req) {
        return NhanVienDto.tu(nhanVienService.them(req.tenDangNhap(), req.matKhau(), req.hoTen(), req.vaiTro()));
    }

    @PutMapping("/{maNV}")
    public NhanVienDto sua(@PathVariable Long maNV, @RequestBody SuaRequest req,
            @RequestAttribute(AuthInterceptor.THUOC_TINH_PHIEN) PhienDangNhap phien) {
        boolean hoatDong = req.hoatDong() == null || req.hoatDong();
        return NhanVienDto.tu(nhanVienService.sua(maNV, req.hoTen(), req.vaiTro(), hoatDong, phien.maNV()));
    }

    @PutMapping("/{maNV}/mat-khau")
    public void datLaiMatKhau(@PathVariable Long maNV, @RequestBody MatKhauRequest req) {
        nhanVienService.datLaiMatKhau(maNV, req.matKhauMoi());
    }

    public record ThemRequest(String tenDangNhap, String matKhau, String hoTen, VaiTro vaiTro) {
    }

    public record SuaRequest(String hoTen, VaiTro vaiTro, Boolean hoatDong) {
    }

    public record MatKhauRequest(String matKhauMoi) {
    }

    public record NhanVienDto(Long maNV, String tenDangNhap, String hoTen, VaiTro vaiTro, boolean hoatDong) {
        static NhanVienDto tu(NhanVien nv) {
            return new NhanVienDto(nv.getMaNV(), nv.getTenDangNhap(), nv.getHoTen(), nv.getVaiTro(),
                    nv.isHoatDong());
        }
    }
}
