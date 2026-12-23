package com.nhom10.nhahang.config;

import java.math.BigDecimal;

import org.springframework.beans.factory.annotation.Value;
import org.springframework.boot.CommandLineRunner;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Component;

import com.nhom10.nhahang.entity.Ban;
import com.nhom10.nhahang.entity.KhuVuc;
import com.nhom10.nhahang.entity.MonAn;
import com.nhom10.nhahang.entity.NhanVien;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.repository.BanRepository;
import com.nhom10.nhahang.repository.KhuVucRepository;
import com.nhom10.nhahang.repository.MonAnRepository;
import com.nhom10.nhahang.repository.NhanVienRepository;

/**
 * CSDL trong thi chi tao tai khoan quanly de dang nhap duoc. Bat nhahang.du-lieu-mau=true
 * de nap them nhan vien, mon, khu vuc va ban mau. Mat khau mau: 123456.
 */
@Component
public class DuLieuMau implements CommandLineRunner {

    public static final String MAT_KHAU_MAU = "123456";

    private final NhanVienRepository nhanVienRepository;
    private final MonAnRepository monAnRepository;
    private final KhuVucRepository khuVucRepository;
    private final BanRepository banRepository;
    private final PasswordEncoder passwordEncoder;
    private final boolean napDuLieuMau;

    public DuLieuMau(NhanVienRepository nhanVienRepository, MonAnRepository monAnRepository,
            KhuVucRepository khuVucRepository, BanRepository banRepository, PasswordEncoder passwordEncoder,
            @Value("${nhahang.du-lieu-mau:false}") boolean napDuLieuMau) {
        this.nhanVienRepository = nhanVienRepository;
        this.monAnRepository = monAnRepository;
        this.khuVucRepository = khuVucRepository;
        this.banRepository = banRepository;
        this.passwordEncoder = passwordEncoder;
        this.napDuLieuMau = napDuLieuMau;
    }

    @Override
    public void run(String... args) {
        if (nhanVienRepository.count() == 0) {
            String hash = passwordEncoder.encode(MAT_KHAU_MAU);
            nhanVienRepository.save(new NhanVien("quanly", hash, "Nguyễn Văn Quản", VaiTro.QUAN_LY));
            if (napDuLieuMau) {
                nhanVienRepository.save(new NhanVien("thungan", hash, "Trần Thị Thu", VaiTro.THU_NGAN));
                nhanVienRepository.save(new NhanVien("phucvu", hash, "Lê Văn Phục", VaiTro.PHUC_VU));
                nhanVienRepository.save(new NhanVien("bep", hash, "Phạm Văn Bếp", VaiTro.BEP));
            }
        }
        if (!napDuLieuMau) {
            return;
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
        if (khuVucRepository.count() == 0) {
            KhuVuc tangTret = khuVucRepository.save(new KhuVuc("Tầng trệt"));
            KhuVuc sanVuon = khuVucRepository.save(new KhuVuc("Sân vườn"));
            KhuVuc vip = khuVucRepository.save(new KhuVuc("Phòng VIP"));
            for (int i = 1; i <= 6; i++) {
                banRepository.save(new Ban("Bàn " + i, 4, tangTret));
            }
            for (int i = 7; i <= 10; i++) {
                banRepository.save(new Ban("Bàn " + i, 6, sanVuon));
            }
            banRepository.save(new Ban("VIP 1", 10, vip));
            banRepository.save(new Ban("VIP 2", 12, vip));
        }
    }
}
