package com.nhom10.nhahang.chatbot;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.time.Instant;
import java.util.Optional;

import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.transaction.annotation.Transactional;

import com.nhom10.nhahang.auth.PhienDangNhap;
import com.nhom10.nhahang.common.LoiNghiepVu;
import com.nhom10.nhahang.entity.VaiTro;
import com.nhom10.nhahang.service.BaoCaoService;
import com.nhom10.nhahang.service.BepService;
import com.nhom10.nhahang.service.GoiMonService;
import com.nhom10.nhahang.service.MonAnService;

/** KAN-21: chatbot. Tat AI trong test de khong goi API that; nhanh AI kiem bang TroLyAi gia. */
@SpringBootTest(properties = "nhahang.chatbot.ai=false")
@Transactional
class ChatbotServiceTest {

    @Autowired
    ChatbotService chatbotService;
    @Autowired
    MonAnService monAnService;
    @Autowired
    GoiMonService goiMonService;
    @Autowired
    BepService bepService;
    @Autowired
    BaoCaoService baoCaoService;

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
        assertEquals("BOT", chatbotService.traLoi("xin chào", phien(VaiTro.THU_NGAN)).cheDo());
    }

    @Test
    void cheDoAiDungDuLieuTheoQuyenVaLoiThiQuayVeBot() {
        String[] duLieuNhan = new String[1];
        TroLyAi aiTraLoi = new TroLyAi(false) {
            @Override
            public boolean dangBat() {
                return true;
            }

            @Override
            public Optional<String> traLoi(String cauHoi, String duLieu, String vaiTro) {
                duLieuNhan[0] = duLieu;
                return Optional.of("Câu trả lời từ AI");
            }
        };
        ChatbotService coAi = new ChatbotService(monAnService, goiMonService, bepService, baoCaoService, aiTraLoi);
        var tl = coAi.traLoi("doanh thu hôm nay", phien(VaiTro.PHUC_VU));
        assertEquals("AI", tl.cheDo());
        assertTrue(duLieuNhan[0].contains("Không có quyền xem"), "Phục vụ không được gửi số doanh thu cho AI");
        assertTrue(duLieuNhan[0].contains("Phở bò"));

        TroLyAi aiLoi = new TroLyAi(false) {
            @Override
            public boolean dangBat() {
                return true;
            }

            @Override
            public Optional<String> traLoi(String cauHoi, String duLieu, String vaiTro) {
                return Optional.empty();
            }
        };
        var veBot = new ChatbotService(monAnService, goiMonService, bepService, baoCaoService, aiLoi)
                .traLoi("Phở bò giá bao nhiêu", phien(VaiTro.PHUC_VU));
        assertEquals("BOT", veBot.cheDo());
        assertTrue(veBot.noiDung().contains("55.000 đ"));
    }
}
