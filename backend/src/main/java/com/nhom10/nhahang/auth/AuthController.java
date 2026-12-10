package com.nhom10.nhahang.auth;

import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestAttribute;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.nhom10.nhahang.entity.VaiTro;

import jakarta.servlet.http.HttpServletRequest;
import jakarta.validation.Valid;
import jakarta.validation.constraints.NotBlank;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    private final AuthService authService;

    public AuthController(AuthService authService) {
        this.authService = authService;
    }

    @PostMapping("/login")
    public NguoiDung dangNhap(@Valid @RequestBody DangNhapRequest req) {
        AuthService.KetQuaDangNhap kq = authService.dangNhap(req.tenDangNhap(), req.matKhau());
        return NguoiDung.tu(kq.token(), kq.phien());
    }

    @GetMapping("/me")
    public NguoiDung toi(@RequestAttribute(AuthInterceptor.THUOC_TINH_PHIEN) PhienDangNhap phien) {
        return NguoiDung.tu(null, phien);
    }

    @PostMapping("/logout")
    public void dangXuat(HttpServletRequest request) {
        authService.dangXuat(AuthInterceptor.layToken(request));
    }

    public record DangNhapRequest(
            @NotBlank(message = "Vui lòng nhập tên đăng nhập") String tenDangNhap,
            @NotBlank(message = "Vui lòng nhập mật khẩu") String matKhau) {
    }

    public record NguoiDung(String token, String tenDangNhap, String hoTen, VaiTro vaiTro) {
        static NguoiDung tu(String token, PhienDangNhap p) {
            return new NguoiDung(token, p.tenDangNhap(), p.hoTen(), p.vaiTro());
        }
    }
}
