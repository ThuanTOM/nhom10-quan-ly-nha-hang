package com.nhom10.nhahang.controller;

import java.math.BigDecimal;
import java.util.List;

import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.nhom10.nhahang.auth.YeuCauVaiTro;
import com.nhom10.nhahang.entity.MonAn;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.service.MonAnService;

@RestController
@RequestMapping("/api/mon-an")
public class MonAnController {

    private final MonAnService monAnService;

    public MonAnController(MonAnService monAnService) {
        this.monAnService = monAnService;
    }

    /** KAN-12: chi tra ve mon con ban (dung khi goi mon). */
    @GetMapping
    public List<MonAn> danhSachConBan() {
        return monAnService.dsConBan();
    }

    /** KAN-18: ca mon ngung ban, cho man hinh Thuc don. */
    @GetMapping("/tat-ca")
    @YeuCauVaiTro(VaiTro.QUAN_LY)
    public List<MonAn> danhSachTatCa() {
        return monAnService.dsTatCa();
    }

    @PostMapping
    @YeuCauVaiTro(VaiTro.QUAN_LY)
    public MonAn them(@RequestBody MonAnRequest req) {
        return monAnService.them(req.tenMon(), req.donGia(), req.conBan() == null || req.conBan());
    }

    @PutMapping("/{maMon}")
    @YeuCauVaiTro(VaiTro.QUAN_LY)
    public MonAn sua(@PathVariable Long maMon, @RequestBody MonAnRequest req) {
        return monAnService.sua(maMon, req.tenMon(), req.donGia(), req.conBan() == null || req.conBan());
    }

    @DeleteMapping("/{maMon}")
    @YeuCauVaiTro(VaiTro.QUAN_LY)
    public KetQuaXoa xoa(@PathVariable Long maMon) {
        boolean daXoa = monAnService.xoa(maMon);
        return new KetQuaXoa(daXoa, daXoa ? "Đã xóa món khỏi thực đơn"
                : "Món đã có trong hóa đơn cũ nên chỉ chuyển sang ngừng bán");
    }

    public record MonAnRequest(String tenMon, BigDecimal donGia, Boolean conBan) {
    }

    public record KetQuaXoa(boolean daXoa, String thongBao) {
    }
}
