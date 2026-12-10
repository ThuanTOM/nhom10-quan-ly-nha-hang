package com.nhom10.nhahang.common;

import org.springframework.http.HttpStatus;

/** Loi nghiep vu tra ve cho client kem ma HTTP va thong bao tieng Viet. */
public class LoiNghiepVu extends RuntimeException {
    private final HttpStatus status;

    public LoiNghiepVu(HttpStatus status, String thongBao) {
        super(thongBao);
        this.status = status;
    }

    public static LoiNghiepVu khongTimThay(String thongBao) {
        return new LoiNghiepVu(HttpStatus.NOT_FOUND, thongBao);
    }

    public static LoiNghiepVu khongHopLe(String thongBao) {
        return new LoiNghiepVu(HttpStatus.BAD_REQUEST, thongBao);
    }

    public HttpStatus getStatus() {
        return status;
    }
}
