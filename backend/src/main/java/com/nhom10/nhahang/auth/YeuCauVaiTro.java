package com.nhom10.nhahang.auth;

import java.lang.annotation.ElementType;
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.annotation.Target;

import com.nhom10.nhahang.entity.VaiTro;

/** Gioi han API chi cho cac vai tro duoc liet ke. Dat tren class hoac method. */
@Target({ ElementType.TYPE, ElementType.METHOD })
@Retention(RetentionPolicy.RUNTIME)
public @interface YeuCauVaiTro {
    VaiTro[] value();
}
