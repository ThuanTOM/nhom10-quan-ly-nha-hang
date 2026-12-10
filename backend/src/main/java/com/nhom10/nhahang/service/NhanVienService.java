package com.nhom10.nhahang.service;

import java.util.List;
import java.util.regex.Pattern;

import org.springframework.http.HttpStatus;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.auth.AuthService;
import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.NhanVien;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.repository.NhanVienRepository;

/**
 * KAN-19: quan ly nhan vien va tai khoan. Khoa tai khoan, doi vai tro hay dat lai mat khau
 * deu huy cac phien dang mo cua nguoi do. Quan ly khong tu khoa / tu ha vai tro cua minh.
 */
@Service
@Transactional
public class NhanVienService {

    private static final Pattern TEN_DANG_NHAP = Pattern.compile("^[a-zA-Z0-9._]{3,50}$");
    static final int MAT_KHAU_TOI_THIEU = 6;

    private final NhanVienRepository nhanVienRepository;
    private final PasswordEncoder passwordEncoder;
    private final AuthService authService;

    public NhanVienService(NhanVienRepository nhanVienRepository, PasswordEncoder passwordEncoder,
            AuthService authService) {
        this.nhanVienRepository = nhanVienRepository;
        this.passwordEncoder = passwordEncoder;
        this.authService = authService;
    }

    @Transactional(readOnly = true)
    public List<NhanVien> ds() {
        return nhanVienRepository.findAllByOrderByHoatDongDescVaiTroAscHoTenAsc();
    }

    public NhanVien them(String tenDangNhap, String matKhau, String hoTen, VaiTro vaiTro) {
        String ten = tenDangNhap == null ? "" : tenDangNhap.trim().toLowerCase();
        if (!TEN_DANG_NHAP.matcher(ten).matches()) {
            throw LoiNghiepVu.khongHopLe(
                    "Tên đăng nhập 3–50 ký tự, chỉ gồm chữ không dấu, số, dấu chấm, gạch dưới");
        }
        if (nhanVienRepository.existsByTenDangNhapIgnoreCase(ten)) {
            throw LoiNghiepVu.khongHopLe("Tên đăng nhập \"" + ten + "\" đã được dùng");
        }
        kiemTraMatKhau(matKhau);
        return nhanVienRepository.save(new NhanVien(ten, passwordEncoder.encode(matKhau),
                chuanHoaHoTen(hoTen), batBuoc(vaiTro)));
    }

    /** maNVThucHien: nguoi dang thao tac, de chan tu khoa / tu doi vai tro. */
    public NhanVien sua(Long maNV, String hoTen, VaiTro vaiTro, boolean hoatDong, Long maNVThucHien) {
        NhanVien nv = layNhanVien(maNV);
        VaiTro vaiTroMoi = batBuoc(vaiTro);
        if (maNV.equals(maNVThucHien)) {
            if (!hoatDong) {
                throw new LoiNghiepVu(HttpStatus.CONFLICT, "Bạn không thể tự khóa tài khoản của mình");
            }
            if (vaiTroMoi != nv.getVaiTro()) {
                throw new LoiNghiepVu(HttpStatus.CONFLICT, "Bạn không thể tự đổi vai trò của mình");
            }
        }
        boolean phaiDangXuat = !hoatDong || vaiTroMoi != nv.getVaiTro();
        nv.setHoTen(chuanHoaHoTen(hoTen));
        nv.setVaiTro(vaiTroMoi);
        nv.setHoatDong(hoatDong);
        if (phaiDangXuat) {
            authService.dangXuatTatCa(maNV);
        }
        return nv;
    }

    public void datLaiMatKhau(Long maNV, String matKhauMoi) {
        NhanVien nv = layNhanVien(maNV);
        kiemTraMatKhau(matKhauMoi);
        nv.setMatKhauHash(passwordEncoder.encode(matKhauMoi));
        authService.dangXuatTatCa(maNV);
    }

    private NhanVien layNhanVien(Long maNV) {
        return nhanVienRepository.findById(maNV)
                .orElseThrow(() -> LoiNghiepVu.khongTimThay("Không tìm thấy nhân viên mã " + maNV));
    }

    private static String chuanHoaHoTen(String hoTen) {
        String ten = hoTen == null ? "" : hoTen.trim().replaceAll("\\s+", " ");
        if (ten.isEmpty() || ten.length() > 100) {
            throw LoiNghiepVu.khongHopLe("Họ tên từ 1 đến 100 ký tự");
        }
        return ten;
    }

    private static VaiTro batBuoc(VaiTro vaiTro) {
        if (vaiTro == null) {
            throw LoiNghiepVu.khongHopLe("Vui lòng chọn vai trò");
        }
        return vaiTro;
    }

    private static void kiemTraMatKhau(String matKhau) {
        if (matKhau == null || matKhau.length() < MAT_KHAU_TOI_THIEU) {
            throw LoiNghiepVu.khongHopLe("Mật khẩu tối thiểu " + MAT_KHAU_TOI_THIEU + " ký tự");
        }
    }
}
