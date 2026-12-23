import { useCallback, useEffect, useMemo, useRef, useState } from 'react'
import StackingToasts from './StackingToasts.jsx'
import { ToastContext } from './toastContext.js'

const THOI_GIAN_SONG = 4500
const THOI_GIAN_THOAT = 280
const TOI_DA = 3

// MicroKit Stacking Toasts: bộ điều phối toast toàn cục, nối với phản hồi API thật.
export default function ToastProvider({ children }) {
  const [toasts, setToasts] = useState([])
  const [tamDung, setTamDung] = useState(false)
  const nextId = useRef(0)
  const conLai = useRef([])

  const dismiss = useCallback((id) => {
    setToasts((ds) =>
      ds.map((t) => (t.id === id && t.leaving === null ? { ...t, leaving: 0 } : t)),
    )
  }, [])

  const push = useCallback((type, title) => {
    if (!title) return
    const id = nextId.current++
    conLai.current[id] = THOI_GIAN_SONG
    setToasts((ds) => {
      const dangSong = ds.filter((t) => t.leaving === null)
      let tiep = ds
      if (dangSong.length >= TOI_DA) {
        const cuNhat = dangSong[0].id
        tiep = tiep.map((t) => (t.id === cuNhat && t.leaving === null ? { ...t, leaving: 0 } : t))
      }
      return [...tiep, { id, type, title, leaving: null }]
    })
  }, [])

  // Đồng hồ riêng của từng toast dừng lại khi người dùng đang xem/không tương tác.
  useEffect(() => {
    if (tamDung) return undefined
    const batDau = Date.now()
    const bangConLai = conLai.current
    const dangSong = toasts.filter((t) => t.leaving === null)
    const timers = dangSong.map((t) =>
      window.setTimeout(
        () =>
          setToasts((ds) =>
            ds.map((x) => (x.id === t.id && x.leaving === null ? { ...x, leaving: 0 } : x)),
          ),
        conLai.current[t.id] ?? THOI_GIAN_SONG,
      ),
    )
    return () => {
      timers.forEach((timer) => window.clearTimeout(timer))
      const daTroi = Date.now() - batDau
      dangSong.forEach((t) => {
        bangConLai[t.id] = Math.max(0, (bangConLai[t.id] ?? THOI_GIAN_SONG) - daTroi)
      })
    }
  }, [tamDung, toasts])

  // Toast đang thoát vẫn được giữ trong lúc chạy hiệu ứng rồi mới bỏ khỏi danh sách.
  useEffect(() => {
    if (!toasts.some((t) => t.leaving !== null)) return undefined
    const timer = window.setTimeout(
      () => setToasts((ds) => ds.filter((t) => t.leaving === null)),
      THOI_GIAN_THOAT,
    )
    return () => window.clearTimeout(timer)
  }, [toasts])

  const api = useMemo(
    () => ({
      thanhCong: (noiDung) => push('success', noiDung),
      baoLoi: (noiDung) => push('error', noiDung),
      thongTin: (noiDung) => push('info', noiDung),
    }),
    [push],
  )

  return (
    <ToastContext.Provider value={api}>
      {children}
      <StackingToasts toasts={toasts} onDismiss={dismiss} onTamDung={setTamDung} />
    </ToastContext.Provider>
  )
}
