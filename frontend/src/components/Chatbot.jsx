import { useEffect, useRef, useState } from 'react'
import { CloseOutlined, MessageOutlined, SendOutlined } from '@ant-design/icons'
import { goiApi } from '../api'

// KAN-24: cau hoi goi y theo vai tro (bot tu viet, khong dung AI ben ngoai).
const GOI_Y_THEO_VAI_TRO = {
  QUAN_LY: ['Doanh thu hôm nay?', 'Còn bàn trống không?', 'Bếp còn bao nhiêu món chờ?', 'Thực đơn hôm nay có gì?'],
  THU_NGAN: ['Còn bàn trống không?', 'Thực đơn hôm nay có gì?', 'Phở bò giá bao nhiêu?'],
  PHUC_VU: ['Còn bàn trống không?', 'Thực đơn hôm nay có gì?', 'Phở bò giá bao nhiêu?', 'Bếp còn bao nhiêu món chờ?'],
  BEP: ['Bếp còn bao nhiêu món chờ?', 'Thực đơn hôm nay có gì?'],
}

// KAN-21: khung chat noi o goc man hinh, dung cho moi vai tro da dang nhap.
export default function Chatbot({ nguoiDung }) {
  const goiY = [...(GOI_Y_THEO_VAI_TRO[nguoiDung.vaiTro] ?? GOI_Y_THEO_VAI_TRO.PHUC_VU), 'Bạn giúp được gì?']
  const [mo, setMo] = useState(false)
  const [tinNhan, setTinNhan] = useState([
    { tu: 'bot', noiDung: `Chào ${nguoiDung.hoTen}! Em là trợ lý của nhà hàng, anh/chị cần hỏi gì ạ?` },
  ])
  const [cauHoi, setCauHoi] = useState('')
  const [dangGui, setDangGui] = useState(false)
  const cuoi = useRef(null)
  const oNhap = useRef(null)
  const nutMo = useRef(null)
  const daMo = useRef(false)

  useEffect(() => {
    cuoi.current?.scrollIntoView({ block: 'end' })
  }, [tinNhan, mo])

  useEffect(() => {
    if (mo) {
      daMo.current = true
      oNhap.current?.focus()
    } else if (daMo.current) {
      daMo.current = false
      nutMo.current?.focus()
    }
  }, [mo])

  function dongChat() {
    setMo(false)
  }

  async function gui(noiDung) {
    const cau = (noiDung ?? cauHoi).trim()
    if (!cau || dangGui) return
    setCauHoi('')
    setTinNhan((ds) => [...ds, { tu: 'toi', noiDung: cau }])
    setDangGui(true)
    try {
      const tl = await goiApi('/chatbot', { method: 'POST', body: { cauHoi: cau } })
      setTinNhan((ds) => [...ds, { tu: 'bot', noiDung: tl.noiDung }])
    } catch (e) {
      setTinNhan((ds) => [...ds, { tu: 'bot', noiDung: e.message, loi: true }])
    } finally {
      setDangGui(false)
    }
  }

  if (!mo) {
    return (
      <button ref={nutMo} type="button" className="nut-chat" onClick={() => setMo(true)} aria-label="Mở trợ lý nhà hàng">
        <MessageOutlined aria-hidden="true" />
      </button>
    )
  }

  return (
    <section
      className="khung-chat"
      aria-label="Trợ lý nhà hàng"
      onKeyDown={(e) => {
        if (e.key === 'Escape') dongChat()
      }}
    >
      <header className="khung-chat__dau">
        <MessageOutlined aria-hidden="true" />
        <strong className="khung-chat__tieu-de">Trợ lý nhà hàng</strong>
        <button type="button" className="nut-mat-khau" onClick={dongChat} aria-label="Đóng trợ lý">
          <CloseOutlined aria-hidden="true" />
        </button>
      </header>
      <div className="ds-tin-nhan" role="log" aria-live="polite" aria-label="Cuộc hội thoại">
        {tinNhan.map((t, i) => (
          <div key={i} className={`tin-nhan ${t.tu}${t.loi ? ' loi' : ''}`}>
            {t.noiDung}
          </div>
        ))}
        {dangGui && <div className="tin-nhan bot dang-go">Đang trả lời…</div>}
        <div ref={cuoi} />
      </div>
      <div className="goi-y-chat" aria-label="Câu hỏi gợi ý">
        {goiY.map((g) => (
          <button key={g} type="button" onClick={() => gui(g)} disabled={dangGui}>
            {g}
          </button>
        ))}
      </div>
      <form
        className="o-nhap-chat"
        onSubmit={(e) => {
          e.preventDefault()
          gui()
        }}
      >
        <input
          ref={oNhap}
          value={cauHoi}
          maxLength={300}
          placeholder="Nhập câu hỏi…"
          onChange={(e) => setCauHoi(e.target.value)}
          aria-label="Câu hỏi"
        />
        <button type="submit" className="nut nut-chinh" disabled={dangGui || !cauHoi.trim()}>
          <SendOutlined aria-hidden="true" />
          <span>Gửi</span>
        </button>
      </form>
    </section>
  )
}
