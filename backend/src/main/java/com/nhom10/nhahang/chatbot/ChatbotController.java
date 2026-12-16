package com.nhom10.nhahang.chatbot;

import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestAttribute;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import com.nhom10.nhahang.auth.AuthInterceptor;
import com.nhom10.nhahang.auth.PhienDangNhap;

/** KAN-21: API chatbot, moi vai tro da dang nhap deu dung duoc (quyen loc ben trong service). */
@RestController
@RequestMapping("/api/chatbot")
public class ChatbotController {

    private final ChatbotService chatbotService;

    public ChatbotController(ChatbotService chatbotService) {
        this.chatbotService = chatbotService;
    }

    @PostMapping
    public ChatbotService.TraLoi hoi(@RequestBody CauHoi req,
            @RequestAttribute(AuthInterceptor.THUOC_TINH_PHIEN) PhienDangNhap phien) {
        return chatbotService.traLoi(req.cauHoi(), phien);
    }

    public record CauHoi(String cauHoi) {
    }
}
