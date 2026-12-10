package com.nhom10.nhahang.service;

import java.math.BigDecimal;
import java.util.List;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.MonAn;
import com.nhom10.nhahang.repository.ChiTietHoaDonRepository;
import com.nhom10.nhahang.repository.MonAnRepository;

/**
 * KAN-18: quan ly thuc don. Mon da tung duoc goi thi khong xoa han (giu lich su hoa don),
 * chi chuyen sang ngung ban.
 */
@Service
@Transactional
public class MonAnService {

    static final BigDecimal GIA_TOI_DA = new BigDecimal("10000000");

    private final MonAnRepository monAnRepository;
    private final ChiTietHoaDonRepository chiTietHoaDonRepository;

    public MonAnService(MonAnRepository monAnRepository, ChiTietHoaDonRepository chiTietHoaDonRepository) {
        this.monAnRepository = monAnRepository;
        this.chiTietHoaDonRepository = chiTietHoaDonRepository;
    }

    @Transactional(readOnly = true)
    public List<MonAn> dsConBan() {
        return monAnRepository.findByConBanTrue();
    }

    @Transactional(readOnly = true)
    public List<MonAn> dsTatCa() {
        return monAnRepository.findAllByOrderByConBanDescTenMonAsc();
    }

    public MonAn them(String tenMon, BigDecimal donGia, boolean conBan) {
        String ten = chuanHoaTen(tenMon);
        kiemTraGia(donGia);
        if (monAnRepository.existsByTenMonIgnoreCase(ten)) {
            throw LoiNghiepVu.khongHopLe("Món \"" + ten + "\" đã có trong thực đơn");
        }
        return monAnRepository.save(new MonAn(null, ten, donGia, conBan));
    }

    /** Doi gia chi anh huong lan goi sau: ChiTietHoaDon da luu don gia luc goi. */
    public MonAn sua(Long maMon, String tenMon, BigDecimal donGia, boolean conBan) {
        MonAn mon = layMon(maMon);
        String ten = chuanHoaTen(tenMon);
        kiemTraGia(donGia);
        if (monAnRepository.existsByTenMonIgnoreCaseAndMaMonNot(ten, maMon)) {
            throw LoiNghiepVu.khongHopLe("Món \"" + ten + "\" đã có trong thực đơn");
        }
        mon.setTenMon(ten);
        mon.setDonGia(donGia);
        mon.setConBan(conBan);
        return mon;
    }

    /** Tra ve true neu xoa han, false neu chi chuyen sang ngung ban. */
    public boolean xoa(Long maMon) {
        MonAn mon = layMon(maMon);
        if (chiTietHoaDonRepository.existsByMonAnMaMon(maMon)) {
            mon.setConBan(false);
            return false;
        }
        monAnRepository.delete(mon);
        return true;
    }

    private MonAn layMon(Long maMon) {
        return monAnRepository.findById(maMon)
                .orElseThrow(() -> LoiNghiepVu.khongTimThay("Không tìm thấy món mã " + maMon));
    }

    private static String chuanHoaTen(String tenMon) {
        String ten = tenMon == null ? "" : tenMon.trim().replaceAll("\s+", " ");
        if (ten.isEmpty() || ten.length() > 100) {
            throw LoiNghiepVu.khongHopLe("Tên món từ 1 đến 100 ký tự");
        }
        return ten;
    }

    private static void kiemTraGia(BigDecimal donGia) {
        if (donGia == null || donGia.signum() <= 0 || donGia.compareTo(GIA_TOI_DA) > 0) {
            throw LoiNghiepVu.khongHopLe("Đơn giá phải lớn hơn 0 và không quá 10.000.000 đ");
        }
        if (donGia.stripTrailingZeros().scale() > 0) {
            throw LoiNghiepVu.khongHopLe("Đơn giá tính theo đồng, không có phần lẻ");
        }
    }
}
