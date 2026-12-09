package com.nhom10.nhahang.service;

import java.util.List;

import org.springframework.http.HttpStatus;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.Ban;
import com.nhom10.nhahang.entity.KhuVuc;
import com.nhom10.nhahang.entity.TrangThaiBan;
import com.nhom10.nhahang.repository.BanRepository;
import com.nhom10.nhahang.repository.KhuVucRepository;

/** KAN-13: quan ly khu vuc va ban. */
@Service
@Transactional
public class BanService {

    private final KhuVucRepository khuVucRepository;
    private final BanRepository banRepository;

    public BanService(KhuVucRepository khuVucRepository, BanRepository banRepository) {
        this.khuVucRepository = khuVucRepository;
        this.banRepository = banRepository;
    }

    // ---------------- Khu vuc ----------------

    @Transactional(readOnly = true)
    public List<KhuVuc> dsKhuVuc() {
        return khuVucRepository.findAll();
    }

    public KhuVuc themKhuVuc(String tenKV) {
        String ten = tenKV.trim();
        if (khuVucRepository.existsByTenKVIgnoreCase(ten)) {
            throw LoiNghiepVu.khongHopLe("Khu vực \"" + ten + "\" đã tồn tại");
        }
        return khuVucRepository.save(new KhuVuc(ten));
    }

    public KhuVuc suaKhuVuc(Long maKV, String tenKV) {
        KhuVuc kv = layKhuVuc(maKV);
        String ten = tenKV.trim();
        if (khuVucRepository.existsByTenKVIgnoreCaseAndMaKVNot(ten, maKV)) {
            throw LoiNghiepVu.khongHopLe("Khu vực \"" + ten + "\" đã tồn tại");
        }
        kv.setTenKV(ten);
        return kv;
    }

    public void xoaKhuVuc(Long maKV) {
        KhuVuc kv = layKhuVuc(maKV);
        if (banRepository.countByKhuVucMaKV(maKV) > 0) {
            throw new LoiNghiepVu(HttpStatus.CONFLICT, "Khu vực còn bàn, hãy chuyển hoặc xóa bàn trước");
        }
        khuVucRepository.delete(kv);
    }

    // ---------------- Ban ----------------

    @Transactional(readOnly = true)
    public List<Ban> dsBan(Long maKV) {
        return maKV == null ? banRepository.findAllByOrderByKhuVucMaKVAscMaBanAsc()
                : banRepository.findByKhuVucMaKVOrderByMaBanAsc(maKV);
    }

    public Ban themBan(String tenBan, int soGhe, Long maKV) {
        KhuVuc kv = layKhuVuc(maKV);
        String ten = tenBan.trim();
        if (banRepository.existsByKhuVucMaKVAndTenBanIgnoreCase(maKV, ten)) {
            throw LoiNghiepVu.khongHopLe("Khu vực " + kv.getTenKV() + " đã có " + ten);
        }
        return banRepository.save(new Ban(ten, soGhe, kv));
    }

    public Ban suaBan(Long maBan, String tenBan, int soGhe, Long maKV) {
        Ban ban = layBan(maBan);
        KhuVuc kv = layKhuVuc(maKV);
        String ten = tenBan.trim();
        if (banRepository.existsByKhuVucMaKVAndTenBanIgnoreCaseAndMaBanNot(maKV, ten, maBan)) {
            throw LoiNghiepVu.khongHopLe("Khu vực " + kv.getTenKV() + " đã có " + ten);
        }
        ban.setTenBan(ten);
        ban.setSoGhe(soGhe);
        ban.setKhuVuc(kv);
        return ban;
    }

    public void xoaBan(Long maBan) {
        Ban ban = layBan(maBan);
        if (ban.getTrangThai() == TrangThaiBan.CO_KHACH) {
            throw new LoiNghiepVu(HttpStatus.CONFLICT, ban.getTenBan() + " đang có khách, không xóa được");
        }
        banRepository.delete(ban);
    }

    public Ban layBan(Long maBan) {
        return banRepository.findById(maBan)
                .orElseThrow(() -> LoiNghiepVu.khongTimThay("Không tìm thấy bàn mã " + maBan));
    }

    private KhuVuc layKhuVuc(Long maKV) {
        return khuVucRepository.findById(maKV)
                .orElseThrow(() -> LoiNghiepVu.khongTimThay("Không tìm thấy khu vực mã " + maKV));
    }
}
