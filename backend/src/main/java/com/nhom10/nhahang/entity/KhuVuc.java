package com.nhom10.nhahang.entity;

import jakarta.persistence.Column;
import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;
import lombok.Data;
import lombok.NoArgsConstructor;

@Entity
@Data
@NoArgsConstructor
public class KhuVuc {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long maKV;

    @Column(nullable = false, unique = true, length = 50)
    private String tenKV;

    public KhuVuc(String tenKV) {
        this.tenKV = tenKV;
    }
}
