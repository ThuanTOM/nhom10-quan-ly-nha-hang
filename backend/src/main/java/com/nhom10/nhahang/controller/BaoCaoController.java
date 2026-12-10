package com.nhom10.nhahang.controller;

import java.time.LocalDate;

import org.springframework.format.annotation.DateTimeFormat;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.nhom10.nhahang.auth.YeuCauVaiTro;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.service.BaoCaoService;

/** KAN-17: bao cao doanh thu, chi Quan ly. */
@RestController
@RequestMapping("/api/bao-cao")
@YeuCauVaiTro(VaiTro.QUAN_LY)
public class BaoCaoController {

    private final BaoCaoService baoCaoService;

    public BaoCaoController(BaoCaoService baoCaoService) {
        this.baoCaoService = baoCaoService;
    }

    @GetMapping("/doanh-thu")
    public BaoCaoService.BaoCaoDoanhThu doanhThu(
            @RequestParam @DateTimeFormat(iso = DateTimeFormat.ISO.DATE) LocalDate tuNgay,
            @RequestParam @DateTimeFormat(iso = DateTimeFormat.ISO.DATE) LocalDate denNgay) {
        return baoCaoService.doanhThu(tuNgay, denNgay);
    }
}
