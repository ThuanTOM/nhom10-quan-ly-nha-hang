package com.nhom10.nhahang.api;

import static org.hamcrest.Matchers.containsString;
import static org.hamcrest.Matchers.hasItem;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.put;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

import java.nio.charset.StandardCharsets;

import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.boot.webmvc.test.autoconfigure.AutoConfigureMockMvc;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;
import org.springframework.test.web.servlet.ResultActions;
import org.springframework.test.web.servlet.request.MockHttpServletRequestBuilder;
import org.springframework.transaction.annotation.Transactional;

import com.jayway.jsonpath.JsonPath;

/**
 * KAN-30: kiem thu API qua HTTP (interceptor, kiem tra du lieu vao, ma loi, JSON tra ve).
 * Dung 4 tai khoan mau; ban va mon do test tu tao, tu hoan tac sau moi ca.
 */
@SpringBootTest
@AutoConfigureMockMvc
@Transactional
class LuongPhucVuApiTest {

    @Autowired
    MockMvc mvc;

    String quanLy;
    String phucVu;
    String bep;
    String thuNgan;
    int maBan;
    int maMon;

    @BeforeEach
    void chuanBi() throws Exception {
        quanLy = dangNhap("quanly");
        phucVu = dangNhap("phucvu");
        bep = dangNhap("bep");
        thuNgan = dangNhap("thungan");
        int maKV = so(goi(post("/api/khu-vuc"), quanLy, "{\"tenKV\":\"KV test API\"}"), "$.maKV");
        maBan = so(goi(post("/api/ban"), quanLy, "{\"tenBan\":\"Bàn API\",\"soGhe\":4,\"maKV\":" + maKV + "}"), "$.maBan");
        maMon = so(goi(post("/api/mon-an"), quanLy, "{\"tenMon\":\"Phở API\",\"donGia\":55000}"), "$.maMon");
    }

    private String dangNhap(String ten) throws Exception {
        String token = JsonPath.read(noiDung(goi(post("/api/auth/login"), null,
                "{\"tenDangNhap\":\"" + ten + "\",\"matKhau\":\"123456\"}").andExpect(status().isOk())), "$.token");
        assertNotNull(token);
        return token;
    }

    private ResultActions goi(MockHttpServletRequestBuilder yeuCau, String token, String json) throws Exception {
        if (token != null) {
            yeuCau.header("Authorization", "Bearer " + token);
        }
        if (json != null) {
            yeuCau.contentType(MediaType.APPLICATION_JSON).content(json);
        }
        return mvc.perform(yeuCau);
    }

    private static String noiDung(ResultActions kq) throws Exception {
        return kq.andReturn().getResponse().getContentAsString(StandardCharsets.UTF_8);
    }

    private static int so(ResultActions kq, String duongDan) throws Exception {
        return JsonPath.read(noiDung(kq.andExpect(status().isOk())), duongDan);
    }

    private int moBan() throws Exception {
        return so(goi(post("/api/ban/" + maBan + "/mo-ban"), phucVu, null), "$.maHD");
    }

    private ResultActions goiMon(int maHD, int soLuong) throws Exception {
        return goi(post("/api/hoa-don/" + maHD + "/mon"), phucVu,
                "{\"maMon\":" + maMon + ",\"soLuong\":" + soLuong + ",\"ghiChu\":\"Ít cay\"}");
    }

    private ResultActions thanhToan(int maHD, int giamGia) throws Exception {
        return goi(post("/api/hoa-don/" + maHD + "/thanh-toan"), thuNgan,
                "{\"giamGiaPhanTram\":" + giamGia + ",\"hinhThuc\":\"TIEN_MAT\"}");
    }

    @Test
    void saiMatKhauThiKhongCapToken() throws Exception {
        goi(post("/api/auth/login"), null, "{\"tenDangNhap\":\"quanly\",\"matKhau\":\"sai\"}")
                .andExpect(status().is4xxClientError())
                .andExpect(jsonPath("$.token").doesNotExist())
                .andExpect(jsonPath("$.loi").isNotEmpty());
    }

    @Test
    void khongCoTokenThi401() throws Exception {
        goi(get("/api/so-do-ban"), null, null).andExpect(status().isUnauthorized());
        goi(get("/api/so-do-ban"), "token-bia", null).andExpect(status().isUnauthorized());
    }

    @Test
    void saiVaiTroThi403() throws Exception {
        goi(get("/api/bao-cao/doanh-thu?tuNgay=2026-12-01&denNgay=2026-12-02"), phucVu, null)
                .andExpect(status().isForbidden());
        goi(get("/api/bep/mon-cho"), thuNgan, null).andExpect(status().isForbidden());
        goi(get("/api/nhan-vien"), bep, null).andExpect(status().isForbidden());
    }

    @Test
    void moBanGoiMonBepLamThanhToan() throws Exception {
        int maHD = moBan();
        int maChiTiet = so(goiMon(maHD, 2), "$.chiTiet[0].id");

        goi(get("/api/bep/mon-cho"), bep, null).andExpect(status().isOk())
                .andExpect(jsonPath("$[*].id", hasItem(maChiTiet)));
        // Bep chua xong thi chua thanh toan duoc
        thanhToan(maHD, 10).andExpect(status().isConflict()).andExpect(jsonPath("$.loi", containsString("bếp chưa làm xong")));

        for (String trangThai : new String[] { "DANG_LAM", "DA_XONG" }) {
            goi(put("/api/bep/mon/" + maChiTiet + "/trang-thai"), bep, "{\"trangThai\":\"" + trangThai + "\"}")
                    .andExpect(status().isOk())
                    .andExpect(jsonPath("$.trangThaiBep").value(trangThai));
        }

        // 110.000 - 10% = 99.000; VAT 8% = 7.920; tong 106.920
        thanhToan(maHD, 10).andExpect(status().isOk())
                .andExpect(jsonPath("$.trangThai").value("DA_THANH_TOAN"))
                .andExpect(jsonPath("$.tienGiam").value(11000))
                .andExpect(jsonPath("$.tienVat").value(7920))
                .andExpect(jsonPath("$.tongTien").value(106920));
        goi(get("/api/so-do-ban"), phucVu, null).andExpect(status().isOk())
                .andExpect(jsonPath("$[?(@.maBan == " + maBan + ")].trangThai").value("TRONG"));
        // Hoa don da dong
        thanhToan(maHD, 0).andExpect(status().isConflict());
    }

    @Test
    void banDangCoKhachThiKhongMoLai() throws Exception {
        moBan();
        goi(post("/api/ban/" + maBan + "/mo-ban"), phucVu, null).andExpect(status().isConflict());
    }

    @Test
    void duLieuKhongHopLeThi400() throws Exception {
        int maHD = moBan();
        goiMon(maHD, 0).andExpect(status().isBadRequest()).andExpect(jsonPath("$.loi").isNotEmpty());
        goi(post("/api/hoa-don/" + maHD + "/mon"), phucVu, "{\"soLuong\":1}")
                .andExpect(status().isBadRequest()).andExpect(jsonPath("$.loi").value("Vui lòng chọn món"));
        goi(get("/api/hoa-don/" + maHD + "/tam-tinh?giamGia=51"), thuNgan, null).andExpect(status().isBadRequest());
        goi(get("/api/hoa-don/999999999"), phucVu, null).andExpect(status().isNotFound());
    }
}
