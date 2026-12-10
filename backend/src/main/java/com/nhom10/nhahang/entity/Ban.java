package com.nhom10.nhahang.entity;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.EnumType;
import jakarta.persistence.Enumerated;
import jakarta.persistence.FetchType;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import jakarta.persistence.JoinColumn;
import jakarta.persistence.ManyToOne;
import lombok.Data;
import lombok.NoArgsConstructor;

@Entity
@Data
@NoArgsConstructor
public class Ban {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long maBan;

    @Column(nullable = false, length = 30)
    private String tenBan;

    private int soGhe;

    @ManyToOne(fetch = FetchType.EAGER, optional = false)
    @JoinColumn(name = "ma_kv")
    private KhuVuc khuVuc;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false, length = 20)
    private TrangThaiBan trangThai = TrangThaiBan.TRONG;

    public Ban(String tenBan, int soGhe, KhuVuc khuVuc) {
        this.tenBan = tenBan;
        this.soGhe = soGhe;
        this.khuVuc = khuVuc;
    }
}
