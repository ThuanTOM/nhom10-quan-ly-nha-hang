package com.nhom10.nhahang.auth;

import java.time.Duration;
import java.time.Instant;
import java.util.Map;
import java.util.Optional;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

import org.springframework.http.HttpStatus;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.NhanVien;
import com.nhom10.nhahang.repository.NhanVienRepository;

/**
 * KAN-11: dang nhap bang ten dang nhap + mat khau, cap token phien.
 * Token luu trong bo nho, het han sau 8 gio khong thao tac.
 */
@Service
public class AuthService {

    static final Duration THOI_GIAN_PHIEN = Duration.ofHours(8);

    private final NhanVienRepository nhanVienRepository;
    private final PasswordEncoder passwordEncoder;
    private final Map<String, PhienDangNhap> phienTheoToken = new ConcurrentHashMap<>();

    public AuthService(NhanVienRepository nhanVienRepository, PasswordEncoder passwordEncoder) {
        this.nhanVienRepository = nhanVienRepository;
        this.passwordEncoder = passwordEncoder;
    }

    public KetQuaDangNhap dangNhap(String tenDangNhap, String matKhau) {
        NhanVien nv = nhanVienRepository.findByTenDangNhap(tenDangNhap.trim())
                .filter(n -> passwordEncoder.matches(matKhau, n.getMatKhauHash()))
                .orElseThrow(() -> new LoiNghiepVu(HttpStatus.UNAUTHORIZED, "Sai tên đăng nhập hoặc mật khẩu"));
        if (!nv.isHoatDong()) {
            throw new LoiNghiepVu(HttpStatus.FORBIDDEN, "Tài khoản đã bị khóa");
        }
        String token = UUID.randomUUID().toString();
        PhienDangNhap phien = new PhienDangNhap(nv.getMaNV(), nv.getTenDangNhap(), nv.getHoTen(),
                nv.getVaiTro(), Instant.now().plus(THOI_GIAN_PHIEN));
        phienTheoToken.put(token, phien);
        return new KetQuaDangNhap(token, phien);
    }

    /** Tra ve phien con hieu luc (va gia han them), hoac rong neu token sai/het han. */
    public Optional<PhienDangNhap> layPhien(String token) {
        if (token == null) {
            return Optional.empty();
        }
        PhienDangNhap phien = phienTheoToken.get(token);
        if (phien == null) {
            return Optional.empty();
        }
        Instant bayGio = Instant.now();
        if (phien.hetHan().isBefore(bayGio)) {
            phienTheoToken.remove(token);
            return Optional.empty();
        }
        PhienDangNhap moi = phien.giaHan(bayGio.plus(THOI_GIAN_PHIEN));
        phienTheoToken.put(token, moi);
        return Optional.of(moi);
    }

    public void dangXuat(String token) {
        if (token != null) {
            phienTheoToken.remove(token);
        }
    }

    /** KAN-19: huy moi phien cua mot nhan vien (khi bi khoa, doi vai tro, dat lai mat khau). */
    public void dangXuatTatCa(Long maNV) {
        phienTheoToken.values().removeIf(p -> p.maNV().equals(maNV));
    }

    public record KetQuaDangNhap(String token, PhienDangNhap phien) {
    }
}
