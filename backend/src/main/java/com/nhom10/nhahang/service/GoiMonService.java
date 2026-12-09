package com.nhom10.nhahang.service;

import java.util.List;
import java.util.Map;
import java.util.function.Function;
import java.util.stream.Collectors;

import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.Ban;
import com.nhom10.nhahang.entity.ChiTietHoaDon;
import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.MonAn;
import com.nhom10.nhahang.entity.TrangThaiBan;
import com.nhom10.nhahang.entity.TrangThaiBep;
import com.nhom10.nhahang.entity.TrangThaiHoaDon;
import com.nhom10.nhahang.repository.BanRepository;
import com.nhom10.nhahang.repository.HoaDonRepository;
import com.nhom10.nhahang.repository.MonAnRepository;

/** KAN-14: so do ban, mo ban, goi mon. */
@Service
@Transactional
public class GoiMonService {

    static final int SO_LUONG_TOI_DA = 50;

    private final BanRepository banRepository;
    private final HoaDonRepository hoaDonRepository;
    private final MonAnRepository monAnRepository;

    public GoiMonService(BanRepository banRepository, HoaDonRepository hoaDonRepository,
            MonAnRepository monAnRepository) {
        this.banRepository = banRepository;
        this.hoaDonRepository = hoaDonRepository;
        this.monAnRepository = monAnRepository;
    }

    /** Danh sach ban kem hoa don dang phuc vu (neu co), de ve so do ban. */
    @Transactional(readOnly = true)
    public List<BanTrenSoDo> soDoBan() {
        Map<Long, HoaDon> hoaDonTheoBan = hoaDonRepository.findByTrangThai(TrangThaiHoaDon.DANG_PHUC_VU).stream()
                .collect(Collectors.toMap(h -> h.getBan().getMaBan(), Function.identity(), (a, b) -> a));
        return banRepository.findAllByOrderByKhuVucMaKVAscMaBanAsc().stream()
                .map(b -> new BanTrenSoDo(b, hoaDonTheoBan.get(b.getMaBan())))
                .toList();
    }

    public HoaDon moBan(Long maBan, String nhanVien) {
        Ban ban = banRepository.findById(maBan)
                .orElseThrow(() -> LoiNghiepVu.khongTimThay("Không tìm thấy bàn mã " + maBan));
        if (ban.getTrangThai() != TrangThaiBan.TRONG) {
            throw new LoiNghiepVu(HttpStatus.CONFLICT, ban.getTenBan() + " đang có khách");
        }
        ban.setTrangThai(TrangThaiBan.CO_KHACH);
        return hoaDonRepository.save(new HoaDon(ban, nhanVien));
    }

    @Transactional(readOnly = true)
    public HoaDon layHoaDon(Long maHD) {
        return hoaDonRepository.findById(maHD)
                .orElseThrow(() -> LoiNghiepVu.khongTimThay("Không tìm thấy hóa đơn mã " + maHD));
    }

    public HoaDon themMon(Long maHD, Long maMon, int soLuong, String ghiChu) {
        HoaDon hd = layHoaDonDangPhucVu(maHD);
        if (soLuong < 1 || soLuong > SO_LUONG_TOI_DA) {
            throw LoiNghiepVu.khongHopLe("Số lượng từ 1 đến " + SO_LUONG_TOI_DA);
        }
        MonAn mon = monAnRepository.findById(maMon)
                .orElseThrow(() -> LoiNghiepVu.khongTimThay("Không tìm thấy món mã " + maMon));
        if (!mon.isConBan()) {
            throw LoiNghiepVu.khongHopLe(mon.getTenMon() + " đã ngừng bán");
        }
        String gc = ghiChu == null || ghiChu.isBlank() ? null : ghiChu.trim();
        hd.getChiTiet().add(new ChiTietHoaDon(hd, mon, soLuong, gc));
        return hoaDonRepository.saveAndFlush(hd); // flush de dong mon moi co id ngay
    }

    /** Chi xoa duoc mon bep chua bat dau lam. */
    public HoaDon xoaMon(Long maHD, Long maChiTiet) {
        HoaDon hd = layHoaDonDangPhucVu(maHD);
        ChiTietHoaDon ct = hd.getChiTiet().stream()
                .filter(c -> c.getId().equals(maChiTiet))
                .findFirst()
                .orElseThrow(() -> LoiNghiepVu.khongTimThay("Món không thuộc hóa đơn này"));
        if (ct.getTrangThaiBep() != TrangThaiBep.CHO_LAM) {
            throw new LoiNghiepVu(HttpStatus.CONFLICT, ct.getTenMon() + " bếp đã làm, không xóa được");
        }
        hd.getChiTiet().remove(ct);
        return hd;
    }

    /** Huy ban mo nham: chi khi chua goi mon nao. */
    public void huyBan(Long maHD) {
        HoaDon hd = layHoaDonDangPhucVu(maHD);
        if (!hd.getChiTiet().isEmpty()) {
            throw new LoiNghiepVu(HttpStatus.CONFLICT, "Bàn đã gọi món, không hủy được");
        }
        hd.setTrangThai(TrangThaiHoaDon.DA_HUY);
        hd.getBan().setTrangThai(TrangThaiBan.TRONG);
    }

    HoaDon layHoaDonDangPhucVu(Long maHD) {
        HoaDon hd = layHoaDon(maHD);
        if (hd.getTrangThai() != TrangThaiHoaDon.DANG_PHUC_VU) {
            throw new LoiNghiepVu(HttpStatus.CONFLICT, "Hóa đơn đã đóng");
        }
        return hd;
    }

    public record BanTrenSoDo(Ban ban, HoaDon hoaDon) {
    }
}
