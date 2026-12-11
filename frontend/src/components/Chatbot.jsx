import { useEffect, useRef, useState } from 'react'
import { goiApi } from '../api'

const GOI_Y = ['Thực đơn hôm nay có gì?', 'Còn bàn trống không?', 'Bếp còn bao nhiêu món chờ?', 'Doanh thu hôm nay?']

// KAN-21: khung chat noi o goc man hinh, dung cho moi vai tro da dang nhap.
export default function Chatbot({ nguoiDung }) {
  const [mo, setMo] = useState(false)
  const [cheDo, setCheDo] = useState('BOT')
  const [tinNhan, setTinNhan] = useState([
    { tu: 'bot', noiDung: `Chào ${nguoiDung.hoTen}! Em là trợ lý của nhà hàng, anh/chị cần hỏi gì ạ?` },
  ])
  const [cauHoi, setCauHoi] = useState('')
  const [dangGui, setDangGui] = useState(false)
  const cuoi = useRef(null)

  useEffect(() => {
    goiApi('/chatbot/trang-thai')
      .then((t) => setCheDo(t.cheDo))
      .catch(() => {})
  }, [])

  useEffect(() => {
    cuoi.current?.scrollIntoView({ block: 'end' })
  }, [tinNhan, mo])

  async function gui(noiDung) {
    const cau = (noiDung ?? cauHoi).trim()
    if (!cau || dangGui) return
    setCauHoi('')
    setTinNhan((ds) => [...ds, { tu: 'toi', noiDung: cau }])
    setDangGui(true)
    try {
      const tl = await goiApi('/chatbot', { method: 'POST', body: { cauHoi: cau } })
      setTinNhan((ds) => [...ds, { tu: 'bot', noiDung: tl.noiDung, cheDo: tl.cheDo }])
    } catch (e) {
      setTinNhan((ds) => [...ds, { tu: 'bot', noiDung: e.message, loi: true }])
    } finally {
      setDangGui(false)
    }
  }

  if (!mo) {
    return (
      <button className="nut-chat" onClick={() => setMo(true)} aria-label="Mở chatbot">
        💬
      </button>
    )
  }

  return (
    <section className="khung-chat" aria-label="Chatbot hỗ trợ">
      <header>
        <strong>Trợ lý nhà hàng</strong>
        <span className={cheDo === 'AI' ? 'nhan nhan-xanh' : 'nhan nhan-vang'}>{cheDo === 'AI' ? 'AI' : 'Bot'}</span>
        <button className="nut nut-phu nut-nho" onClick={() => setMo(false)} aria-label="Đóng chatbot">
          ✕
        </button>
      </header>
      <div className="ds-tin-nhan" role="log" aria-live="polite">
        {tinNhan.map((t, i) => (
          <div key={i} className={`tin-nhan ${t.tu}${t.loi ? ' loi' : ''}`}>
            {t.noiDung}
          </div>
        ))}
        {dangGui && <div className="tin-nhan bot dang-go">Đang trả lời…</div>}
        <div ref={cuoi} />
      </div>
      <div className="goi-y-chat">
        {GOI_Y.map((g) => (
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
          value={cauHoi}
          maxLength={300}
          placeholder="Nhập câu hỏi…"
          onChange={(e) => setCauHoi(e.target.value)}
          aria-label="Câu hỏi"
        />
        <button className="nut nut-chinh" disabled={dangGui || !cauHoi.trim()}>
          Gửi
        </button>
      </form>
    </section>
  )
}
