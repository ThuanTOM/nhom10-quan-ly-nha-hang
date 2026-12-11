package com.nhom10.nhahang.entity;

import java.math.BigDecimal;
import java.time.LocalDateTime;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.Id;
import lombok.Data;
import lombok.NoArgsConstructor;

/** KAN-22: mot lan chuyen sang VNPay de thanh toan mot hoa don. Ma giao dich = vnp_TxnRef. */
@Entity
@Data
@NoArgsConstructor
public class GiaoDichVnPay {

    public enum TrangThai { CHO_THANH_TOAN, THANH_CONG, THAT_BAI }

    @Id
    @Column(length = 40)
    private String maGiaoDich;
    private Long maHD;
    private int giamGiaPhanTram;
    private BigDecimal soTien;
    private String thuNgan;
    private LocalDateTime taoLuc;

    @Enumerated(EnumType.STRING)
    private TrangThai trangThai = TrangThai.CHO_THANH_TOAN;

    /** vnp_ResponseCode cuoi cung VNPay tra ve. */
    private String maPhanHoi;
    /** vnp_TransactionNo ben VNPay. */
    private String maGiaoDichVnp;
    private String nganHang;
    private LocalDateTime capNhatLuc;
}
