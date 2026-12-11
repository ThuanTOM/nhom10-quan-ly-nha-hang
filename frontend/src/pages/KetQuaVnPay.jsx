import { useEffect, useRef, useState } from 'react'
import { dinhDangTien, goiApi } from '../api'

// KAN-22: trang VNPay chuyen ve sau khi khach thanh toan; may chu kiem chu ky roi moi ghi nhan.
export default function KetQuaVnPay({ onXong }) {
  const [ketQua, setKetQua] = useState(null)
  const [loi, setLoi] = useState('')
  const daGoi = useRef(false)

  useEffect(() => {
    if (daGoi.current) return
    daGoi.current = true
    goiApi(`/vnpay/ket-qua${window.location.search}`)
      .then(setKetQua)
      .catch((e) => setLoi(e.message))
  }, [])

  const thanhCong = ketQua?.thanhCong
  return (
    <div className="the" style={{ maxWidth: 520, margin: '24px auto', textAlign: 'center' }}>
      <h2>Kết quả thanh toán VNPay</h2>
      {!ketQua && !loi && <p className="mo-ta">Đang xác nhận với máy chủ...</p>}
      {loi && <p className="thong-bao-loi">{loi}</p>}
      {ketQua && (
        <>
          <p style={{ fontSize: 40, margin: '8px 0' }}>{thanhCong ? '✅' : '⚠️'}</p>
          <p className={thanhCong ? 'thong-bao-ok' : 'thong-bao-loi'}>{ketQua.thongBao}</p>
          {ketQua.maHD && (
            <p className="mo-ta">
              Hóa đơn #{ketQua.maHD} · {dinhDangTien(ketQua.soTien)}
            </p>
          )}
        </>
      )}
      <button className="nut nut-chinh" onClick={onXong} style={{ marginTop: 12 }}>
        Về sơ đồ bàn
      </button>
    </div>
  )
}
