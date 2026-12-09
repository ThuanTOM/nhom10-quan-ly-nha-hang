package com.nhom10.nhahang.service;

import java.util.EnumSet;
import java.util.List;

import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.ChiTietHoaDon;
import com.nhom10.nhahang.entity.TrangThaiBep;
import com.nhom10.nhahang.entity.TrangThaiHoaDon;
import com.nhom10.nhahang.repository.ChiTietHoaDonRepository;

/** KAN-15: bep xem mon cho lam theo thu tu goi va cap nhat trang thai. */
@Service
@Transactional
public class BepService {

    private final ChiTietHoaDonRepository chiTietRepository;

    public BepService(ChiTietHoaDonRepository chiTietRepository) {
        this.chiTietRepository = chiTietRepository;
    }

    /** Mon chua xong cua cac ban dang phuc vu, mon goi truoc dung truoc. */
    @Transactional(readOnly = true)
    public List<ChiTietHoaDon> monChuaXong() {
        return chiTietRepository.timTheoTrangThaiBep(EnumSet.of(TrangThaiBep.CHO_LAM, TrangThaiBep.DANG_LAM))
                .stream()
                .filter(c -> c.getHoaDon().getTrangThai() == TrangThaiHoaDon.DANG_PHUC_VU)
                .toList();
    }

    /** Chi cho chuyen trang thai tien len: Cho lam -> Dang lam -> Da xong. */
    public ChiTietHoaDon capNhatTrangThai(Long maChiTiet, TrangThaiBep moi) {
        ChiTietHoaDon ct = chiTietRepository.findById(maChiTiet)
                .orElseThrow(() -> LoiNghiepVu.khongTimThay("Không tìm thấy món mã " + maChiTiet));
        if (ct.getHoaDon().getTrangThai() != TrangThaiHoaDon.DANG_PHUC_VU) {
            throw new LoiNghiepVu(HttpStatus.CONFLICT, "Hóa đơn đã đóng");
        }
        if (moi == null || moi.ordinal() <= ct.getTrangThaiBep().ordinal()) {
            throw LoiNghiepVu.khongHopLe("Không thể chuyển " + ct.getTenMon() + " về trạng thái trước");
        }
        ct.setTrangThaiBep(moi);
        return ct;
    }
}
