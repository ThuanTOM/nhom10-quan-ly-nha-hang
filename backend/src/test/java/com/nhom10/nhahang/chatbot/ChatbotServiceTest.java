package com.nhom10.nhahang.chatbot;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.time.Instant;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.auth.PhienDangNhap;
import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.VaiTro;

/** KAN-21, KAN-24: chatbot tu viet theo luat. */
@SpringBootTest
@Transactional
class ChatbotServiceTest {

    @Autowired
    ChatbotService chatbotService;

    private static PhienDangNhap phien(VaiTro v) {
        return new PhienDangNhap(1L, "test", "Test", v, Instant.now().plusSeconds(60));
    }

    @Test
    void boDauVaChuanHoa() {
        assertEquals("pho bo gia bao nhieu", ChatbotService.boDau("  Phở BÒ   giá bao nhiêu?? "));
        assertEquals("doanh thu", ChatbotService.boDau("Đoanh thu"));
    }

    @Test
    void hoiGiaMonCoDauVaKhongDau() {
        String a = chatbotService.traLoiBot("Phở bò giá bao nhiêu?", VaiTro.PHUC_VU);
        String b = chatbotService.traLoiBot("pho bo bao nhieu tien", VaiTro.PHUC_VU);
        assertTrue(a.contains("Phở bò") && a.contains("55.000 đ"), a);
        assertEquals(a, b);
    }

    @Test
    void thucDonChiCoMonConBan() {
        String tl = chatbotService.traLoiBot("Thực đơn hôm nay có gì?", VaiTro.PHUC_VU);
        assertTrue(tl.startsWith("Thực đơn đang bán"), tl);
        assertFalse(tl.contains("Lẩu thái"), "Lẩu thái đang ngừng bán, không được liệt kê");
        assertTrue(chatbotService.traLoiBot("món nào còn bán", VaiTro.BEP).startsWith("Thực đơn đang bán"));
    }

    @Test
    void hoiBanTrongVaBep() {
        assertTrue(chatbotService.traLoiBot("Còn bàn trống không?", VaiTro.PHUC_VU).contains("bàn trống"));
        assertTrue(chatbotService.traLoiBot("bep con bao nhieu mon cho", VaiTro.BEP).startsWith("Bếp"));
    }

    @Test
    void doanhThuChiQuanLyXemDuoc() {
        assertTrue(chatbotService.traLoiBot("Doanh thu hôm nay?", VaiTro.PHUC_VU).contains("chỉ Quản lý"));
        assertTrue(chatbotService.traLoiBot("Doanh thu hôm nay?", VaiTro.QUAN_LY).startsWith("Doanh thu hôm nay:"));
    }

    @Test
    void cauKhongHieuThiGoiYVaCauRongThiBaoLoi() {
        assertTrue(chatbotService.traLoiBot("thời tiết mai thế nào", VaiTro.THU_NGAN).contains("Em có thể trả lời"));
        assertThrows(LoiNghiepVu.class, () -> chatbotService.traLoi("   ", phien(VaiTro.THU_NGAN)));
        assertTrue(chatbotService.traLoi("xin chào", phien(VaiTro.THU_NGAN)).noiDung().startsWith("Chào bạn"));
    }

    @Test
    void hoiGiupThiLietKeTheoVaiTro() {
        String tl = chatbotService.traLoiBot("Bạn giúp được gì?", VaiTro.BEP);
        assertTrue(tl.contains("vai trò Bếp") && tl.contains("Em có thể trả lời"), tl);
        assertTrue(chatbotService.traLoiBot("huong dan", VaiTro.QUAN_LY).contains("vai trò Quản lý"));
        // Cau co chu "giup" nhung hoi gia mon thi van tra loi gia.
        assertTrue(chatbotService.traLoiBot("giúp tôi xem phở bò giá bao nhiêu", VaiTro.PHUC_VU).contains("55.000 đ"));
    }

    @Test
    void cauHoiCoBan() {
        assertTrue(chatbotService.traLoiBot("Mấy giờ mở cửa?", VaiTro.PHUC_VU).startsWith("Nhà hàng mở cửa"));
        assertTrue(chatbotService.traLoiBot("Thanh toán bằng gì?", VaiTro.PHUC_VU).contains("VNPay"));
        assertTrue(chatbotService.traLoiBot("VAT bao nhiêu?", VaiTro.THU_NGAN).contains("VAT 8%"));
        assertTrue(chatbotService.traLoiBot("Cách gọi món?", VaiTro.PHUC_VU).startsWith("Cách gọi món"));
        String tt = chatbotService.traLoiBot("làm sao để thanh toán", VaiTro.PHUC_VU);
        assertTrue(tt.startsWith("Cách thanh toán") && tt.contains("chỉ Thu ngân và Quản lý"), tt);
        assertFalse(chatbotService.traLoiBot("cach thanh toan", VaiTro.THU_NGAN).contains("chỉ Thu ngân"));
        assertTrue(chatbotService.traLoiBot("Món nào rẻ nhất?", VaiTro.PHUC_VU).startsWith("Món rẻ nhất đang bán"));
        assertTrue(chatbotService.traLoiBot("mon nao dat nhat", VaiTro.PHUC_VU).startsWith("Món đắt nhất đang bán"));
        assertTrue(chatbotService.traLoiBot("Nhà hàng có bao nhiêu bàn?", VaiTro.PHUC_VU).startsWith("Nhà hàng có"));
        assertTrue(chatbotService.traLoiBot("Hôm nay ngày mấy?", VaiTro.BEP).startsWith("Bây giờ là"));
        // Cau hoi du lieu cu khong bi cau hoi co ban chan mat.
        assertTrue(chatbotService.traLoiBot("Còn bàn trống không?", VaiTro.PHUC_VU).contains("bàn trống"));
    }
}
