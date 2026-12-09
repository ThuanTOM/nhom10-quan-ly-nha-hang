package com.nhom10.nhahang.service;

import java.math.BigDecimal;
import java.math.RoundingMode;
import java.time.LocalDate;
import java.time.temporal.ChronoUnit;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.ChiTietHoaDon;
import com.nhom10.nhahang.entity.HoaDon;
import com.nhom10.nhahang.entity.TrangThaiHoaDon;
import com.nhom10.nhahang.repository.HoaDonRepository;

/** KAN-17: bao cao doanh thu theo ngay va mon ban chay, chi tinh hoa don da thanh toan. */
@Service
@Transactional(readOnly = true)
public class BaoCaoService {

    static final int SO_NGAY_TOI_DA = 366;
    static final int SO_MON_BAN_CHAY = 5;

    private final HoaDonRepository hoaDonRepository;

    public BaoCaoService(HoaDonRepository hoaDonRepository) {
        this.hoaDonRepository = hoaDonRepository;
    }

    public BaoCaoDoanhThu doanhThu(LocalDate tuNgay, LocalDate denNgay) {
        if (tuNgay == null || denNgay == null) {
            throw LoiNghiepVu.khongHopLe("Vui lòng chọn từ ngày và đến ngày");
        }
        if (tuNgay.isAfter(denNgay)) {
            throw LoiNghiepVu.khongHopLe("Từ ngày phải trước hoặc bằng đến ngày");
        }
        if (ChronoUnit.DAYS.between(tuNgay, denNgay) >= SO_NGAY_TOI_DA) {
            throw LoiNghiepVu.khongHopLe("Chỉ xem tối đa " + SO_NGAY_TOI_DA + " ngày");
        }
        List<HoaDon> hoaDon = hoaDonRepository.findByTrangThaiAndGioRaBetweenOrderByGioRaAsc(
                TrangThaiHoaDon.DA_THANH_TOAN, tuNgay.atStartOfDay(), denNgay.plusDays(1).atStartOfDay());

        // Moi ngay trong khoang deu co dong (ke ca ngay khong ban duoc) de bieu do lien mach.
        Map<LocalDate, long[]> demTheoNgay = new LinkedHashMap<>();
        Map<LocalDate, BigDecimal> tienTheoNgay = new LinkedHashMap<>();
        for (LocalDate d = tuNgay; !d.isAfter(denNgay); d = d.plusDays(1)) {
            demTheoNgay.put(d, new long[1]);
            tienTheoNgay.put(d, BigDecimal.ZERO);
        }
        Map<String, MonBanChay> theoMon = new LinkedHashMap<>();
        BigDecimal tong = BigDecimal.ZERO;
        for (HoaDon h : hoaDon) {
            LocalDate ngay = h.getGioRa().toLocalDate();
            demTheoNgay.get(ngay)[0]++;
            tienTheoNgay.merge(ngay, h.getTongTien(), BigDecimal::add);
            tong = tong.add(h.getTongTien());
            for (ChiTietHoaDon c : h.getChiTiet()) {
                theoMon.merge(c.getTenMon(), new MonBanChay(c.getTenMon(), c.getSoLuong(), c.thanhTien()),
                        (a, b) -> new MonBanChay(a.tenMon(), a.soLuong() + b.soLuong(), a.doanhThu().add(b.doanhThu())));
            }
        }
        List<DongNgay> theoNgay = new ArrayList<>();
        demTheoNgay.forEach((ngay, dem) -> theoNgay.add(new DongNgay(ngay, dem[0], tienTheoNgay.get(ngay))));
        List<MonBanChay> banChay = theoMon.values().stream()
                .sorted(Comparator.comparingLong(MonBanChay::soLuong).reversed()
                        .thenComparing(MonBanChay::doanhThu, Comparator.reverseOrder()))
                .limit(SO_MON_BAN_CHAY)
                .toList();
        BigDecimal trungBinh = hoaDon.isEmpty() ? BigDecimal.ZERO
                : tong.divide(BigDecimal.valueOf(hoaDon.size()), 0, RoundingMode.HALF_UP);
        return new BaoCaoDoanhThu(tuNgay, denNgay, hoaDon.size(), tong, trungBinh, theoNgay, banChay);
    }

    public record DongNgay(LocalDate ngay, long soHoaDon, BigDecimal doanhThu) {
    }

    public record MonBanChay(String tenMon, long soLuong, BigDecimal doanhThu) {
    }

    public record BaoCaoDoanhThu(LocalDate tuNgay, LocalDate denNgay, long soHoaDon, BigDecimal tongDoanhThu,
            BigDecimal trungBinhHoaDon, List<DongNgay> theoNgay, List<MonBanChay> monBanChay) {
    }
}
