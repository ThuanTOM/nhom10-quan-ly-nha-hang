package com.nhom10.nhahang.common;

import java.util.Map;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class XuLyLoiToanCuc {

    @ExceptionHandler(LoiNghiepVu.class)
    public ResponseEntity<Map<String, String>> loiNghiepVu(LoiNghiepVu e) {
        return ResponseEntity.status(e.getStatus()).body(Map.of("loi", e.getMessage()));
    }

    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity<Map<String, String>> duLieuKhongHopLe(MethodArgumentNotValidException e) {
        String thongBao = e.getBindingResult().getFieldErrors().stream()
                .findFirst()
                .map(f -> f.getDefaultMessage())
                .orElse("Dữ liệu không hợp lệ");
        return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(Map.of("loi", thongBao));
    }
}
