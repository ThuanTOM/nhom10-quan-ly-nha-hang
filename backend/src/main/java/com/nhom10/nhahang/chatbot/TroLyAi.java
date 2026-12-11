package com.nhom10.nhahang.chatbot;

import java.util.Optional;
import java.util.stream.Collectors;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Component;

import com.anthropic.client.AnthropicClient;
import com.anthropic.client.okhttp.AnthropicOkHttpClient;
import com.anthropic.models.beta.AnthropicBeta;
import com.anthropic.models.beta.messages.BetaMessage;
import com.anthropic.models.beta.messages.BetaOutputConfig;
import com.anthropic.models.beta.messages.MessageCreateParams;

/**
 * KAN-21: che do AI (tuy chon) cua chatbot, goi Claude qua SDK chinh thuc.
 * Chi bat khi may chu co bien moi truong ANTHROPIC_API_KEY. Moi loi deu tra ve rong
 * de ChatbotService quay ve che do bot thuong.
 */
@Component
public class TroLyAi {

    private static final Logger log = LoggerFactory.getLogger(TroLyAi.class);

    static final String MO_HINH = "claude-opus-5-5";

    private static final String HUONG_DAN = """
            Bạn là trợ lý chatbot nội bộ của phần mềm quản lý nhà hàng Nhóm 10.
            Người hỏi là nhân viên nhà hàng. Trả lời bằng tiếng Việt, ngắn gọn (tối đa khoảng 6 dòng), thân thiện.
            Chỉ dùng số liệu trong phần DỮ LIỆU HỆ THỐNG ở tin nhắn của người dùng; không tự bịa món, giá, bàn hay doanh thu.
            Nếu dữ liệu không có thông tin được hỏi (kể cả vì vai trò người hỏi không được xem), nói rõ là không có hoặc không có quyền xem.
            Không làm thao tác thay người dùng (mở bàn, thanh toán...); chỉ hướng dẫn họ vào màn hình tương ứng.
            Viết số tiền theo kiểu Việt Nam, ví dụ 120.000 đ.
            """;

    private final boolean batAi;
    private volatile AnthropicClient client;

    public TroLyAi(@Value("${nhahang.chatbot.ai:true}") boolean choPhepAi) {
        String key = System.getenv("ANTHROPIC_API_KEY");
        this.batAi = choPhepAi && key != null && !key.isBlank();
    }

    public boolean dangBat() {
        return batAi;
    }

    /** Tra ve cau tra loi cua AI, hoac rong neu chua bat / loi / bi tu choi. */
    public Optional<String> traLoi(String cauHoi, String duLieuHeThong, String vaiTro) {
        if (!batAi) {
            return Optional.empty();
        }
        try {
            MessageCreateParams params = MessageCreateParams.builder()
                    .model(MO_HINH)
                    .maxTokens(2048L)
                    .system(HUONG_DAN)
                    .outputConfig(BetaOutputConfig.builder().effort(BetaOutputConfig.Effort.LOW).build())
                    .fallbacksDefault()
                    .addBeta(AnthropicBeta.SERVER_SIDE_FALLBACK_2026_07_01)
                    .addUserMessage("VAI TRÒ NGƯỜI HỎI: " + vaiTro + "\n\nDỮ LIỆU HỆ THỐNG (thời điểm hiện tại):\n"
                            + duLieuHeThong + "\n\nCÂU HỎI: " + cauHoi)
                    .build();
            BetaMessage kq = layClient().beta().messages().create(params);
            if (kq.stopReason().map(r -> r.toString().equals("refusal")).orElse(false)) {
                return Optional.empty();
            }
            String text = kq.content().stream()
                    .flatMap(b -> b.text().stream())
                    .map(t -> t.text())
                    .collect(Collectors.joining("\n"))
                    .trim();
            return text.isEmpty() ? Optional.empty() : Optional.of(text);
        } catch (RuntimeException e) {
            log.warn("Chatbot AI loi, quay ve che do bot thuong: {}", e.getMessage());
            return Optional.empty();
        }
    }

    private AnthropicClient layClient() {
        if (client == null) {
            synchronized (this) {
                if (client == null) {
                    client = AnthropicOkHttpClient.fromEnv();
                }
            }
        }
        return client;
    }
}
