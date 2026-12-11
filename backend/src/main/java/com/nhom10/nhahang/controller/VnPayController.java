package com.nhom10.nhahang.controller;

import java.util.Map;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestAttribute;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.nhom10.nhahang.auth.AuthInterceptor;
import com.nhom10.nhahang.auth.PhienDangNhap;
import com.nhom10.nhahang.auth.YeuCauVaiTro;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.service.VnPayService;

import jakarta.servlet.http.HttpServletRequest;

/** KAN-22: thanh toan qua VNPay. */
@RestController
public class VnPayController {

    private final VnPayService vnPayService;

    public VnPayController(VnPayService vnPayService) {
        this.vnPayService = vnPayService;
    }

    @GetMapping("/api/vnpay/cau-hinh")
    public Map<String, Object> cauHinh() {
        return Map.of("daCauHinh", vnPayService.daCauHinh());
    }

    /** Thu ngan bam "Thanh toan VNPay": tra ve URL de trinh duyet chuyen sang VNPay. */
    @PostMapping("/api/hoa-don/{maHD}/vnpay")
    @YeuCauVaiTro({ VaiTro.THU_NGAN, VaiTro.QUAN_LY })
    public Map<String, String> taoThanhToan(@PathVariable Long maHD, @RequestParam(defaultValue = "0") int giamGia,
            @RequestAttribute(AuthInterceptor.THUOC_TINH_PHIEN) PhienDangNhap phien, HttpServletRequest request) {
        String ip = request.getHeader("X-Forwarded-For");
        ip = ip != null ? ip.split(",")[0].trim() : request.getRemoteAddr();
        return Map.of("url", vnPayService.taoUrlThanhToan(maHD, giamGia, phien.hoTen(), ip));
    }

    /** Trang ket qua (Return URL) gui lai cac tham so vnp_* de may chu kiem chu ky va ghi nhan. */
    @GetMapping("/api/vnpay/ket-qua")
    public VnPayService.KetQua ketQua(@RequestParam Map<String, String> thamSo) {
        return vnPayService.xuLyKetQua(thamSo);
    }

    /** IPN: VNPay goi thang may chu (khong co token dang nhap, chi tin chu ky). */
    @GetMapping("/api/vnpay/ipn")
    public Map<String, String> ipn(@RequestParam Map<String, String> thamSo) {
        return vnPayService.xuLyKetQua(thamSo).phanHoiIpn();
    }
}
