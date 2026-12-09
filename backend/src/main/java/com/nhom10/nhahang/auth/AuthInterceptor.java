package com.nhom10.nhahang.auth;

import java.io.IOException;
import java.util.Arrays;

import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Component;
import org.springframework.web.method.HandlerMethod;
import org.springframework.web.servlet.HandlerInterceptor;

import jakarta.servlet.http.HttpServletRequest;
import jakarta.servlet.http.HttpServletResponse;

/** Kiem tra token Bearer va quyen theo vai tro cho moi API (tru dang nhap, health). */
@Component
public class AuthInterceptor implements HandlerInterceptor {

    public static final String THUOC_TINH_PHIEN = "phien";

    private final AuthService authService;

    public AuthInterceptor(AuthService authService) {
        this.authService = authService;
    }

    @Override
    public boolean preHandle(HttpServletRequest request, HttpServletResponse response, Object handler)
            throws IOException {
        if (!(handler instanceof HandlerMethod method) || "OPTIONS".equals(request.getMethod())) {
            return true;
        }
        PhienDangNhap phien = authService.layPhien(layToken(request)).orElse(null);
        if (phien == null) {
            return tuChoi(response, HttpStatus.UNAUTHORIZED, "Bạn chưa đăng nhập hoặc phiên đã hết hạn");
        }
        YeuCauVaiTro yeuCau = method.getMethodAnnotation(YeuCauVaiTro.class);
        if (yeuCau == null) {
            yeuCau = method.getBeanType().getAnnotation(YeuCauVaiTro.class);
        }
        if (yeuCau != null && Arrays.stream(yeuCau.value()).noneMatch(v -> v == phien.vaiTro())) {
            return tuChoi(response, HttpStatus.FORBIDDEN, "Bạn không có quyền dùng chức năng này");
        }
        request.setAttribute(THUOC_TINH_PHIEN, phien);
        return true;
    }

    static String layToken(HttpServletRequest request) {
        String header = request.getHeader("Authorization");
        if (header != null && header.startsWith("Bearer ")) {
            return header.substring(7).trim();
        }
        return null;
    }

    private boolean tuChoi(HttpServletResponse response, HttpStatus status, String thongBao) throws IOException {
        response.setStatus(status.value());
        response.setContentType("application/json;charset=UTF-8");
        response.getWriter().write("{\"loi\":\"" + thongBao + "\"}");
        return false;
    }
}
