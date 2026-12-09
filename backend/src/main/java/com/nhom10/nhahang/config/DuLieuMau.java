package com.nhom10.nhahang.config;

import java.math.BigDecimal;

import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;

import com.nhom10.nhahang.entity.MonAn;
import com.nhom10.nhahang.entity.NhanVien;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.repository.MonAnRepository;
import com.nhom10.nhahang.repository.NhanVienRepository;

/** Nap du lieu mau khi CSDL con trong (moi lan chay H2). Mat khau mau: 123456. */
@Component
public class DuLieuMau implements CommandLineRunner {

    public static final String MAT_KHAU_MAU = "123456";

    private final NhanVienRepository nhanVienRepository;
    private final MonAnRepository monAnRepository;
    private final PasswordEncoder passwordEncoder;

    public DuLieuMau(NhanVienRepository nhanVienRepository, MonAnRepository monAnRepository,
            PasswordEncoder passwordEncoder) {
        this.nhanVienRepository = nhanVienRepository;
        this.monAnRepository = monAnRepository;
        this.passwordEncoder = passwordEncoder;
    }

    @Override
    public void run(String... args) {
        if (nhanVienRepository.count() == 0) {
            String hash = passwordEncoder.encode(MAT_KHAU_MAU);
            nhanVienRepository.save(new NhanVien("quanly", hash, "Nguyễn Văn Quản", VaiTro.QUAN_LY));
            nhanVienRepository.save(new NhanVien("thungan", hash, "Trần Thị Thu", VaiTro.THU_NGAN));
            nhanVienRepository.save(new NhanVien("phucvu", hash, "Lê Văn Phục", VaiTro.PHUC_VU));
            nhanVienRepository.save(new NhanVien("bep", hash, "Phạm Văn Bếp", VaiTro.BEP));
        }
        if (monAnRepository.count() == 0) {
            monAnRepository.save(new MonAn(null, "Phở bò", new BigDecimal("55000"), true));
            monAnRepository.save(new MonAn(null, "Cơm chiên hải sản", new BigDecimal("65000"), true));
            monAnRepository.save(new MonAn(null, "Gỏi cuốn tôm thịt", new BigDecimal("45000"), true));
            monAnRepository.save(new MonAn(null, "Bò lúc lắc", new BigDecimal("120000"), true));
            monAnRepository.save(new MonAn(null, "Trà đá", new BigDecimal("5000"), true));
            monAnRepository.save(new MonAn(null, "Nước cam", new BigDecimal("30000"), true));
            monAnRepository.save(new MonAn(null, "Lẩu thái", new BigDecimal("250000"), false));
        }
    }
}
