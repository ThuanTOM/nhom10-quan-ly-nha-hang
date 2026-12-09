package com.nhom10.nhahang.controller;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestAttribute;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.nhom10.nhahang.auth.AuthInterceptor;
import com.nhom10.nhahang.auth.PhienDangNhap;
import com.nhom10.nhahang.auth.YeuCauVaiTro;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.service.ThanhToanService;

import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;

/** KAN-16: API thanh toan, chi Thu ngan va Quan ly. */
@RestController
@RequestMapping("/api/hoa-don/{maHD}")
@YeuCauVaiTro({ VaiTro.THU_NGAN, VaiTro.QUAN_LY })
public class ThanhToanController {

    private final ThanhToanService thanhToanService;

    public ThanhToanController(ThanhToanService thanhToanService) {
        this.thanhToanService = thanhToanService;
    }

    @GetMapping("/tam-tinh")
    public ThanhToanService.BangTinh xemTruoc(@PathVariable Long maHD,
            @RequestParam(defaultValue = "0") int giamGia) {
        return thanhToanService.xemTruoc(maHD, giamGia);
    }

    @PostMapping("/thanh-toan")
    public HoaDonDto thanhToan(@PathVariable Long maHD, @Valid @RequestBody ThanhToanRequest req,
            @RequestAttribute(AuthInterceptor.THUOC_TINH_PHIEN) PhienDangNhap phien) {
        return HoaDonDto.tu(thanhToanService.thanhToan(maHD, req.giamGiaPhanTram(), req.hinhThuc(), phien.hoTen()));
    }

    public record ThanhToanRequest(int giamGiaPhanTram,
            @NotBlank(message = "Vui lòng chọn hình thức thanh toán") String hinhThuc) {
    }
}
