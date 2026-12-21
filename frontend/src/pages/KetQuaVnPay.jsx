import { useEffect, useRef, useState } from 'react'
import {
  ArrowRightOutlined, CheckCircleFilled, ExclamationCircleFilled, LoadingOutlined,
} from '@ant-design/icons'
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
  const trangThai = ketQua ? (thanhCong ? 'ok' : 'loi') : loi ? 'loi' : 'cho'

  return (
    <div className={`the the--dinh ket-qua-vnpay ket-qua-vnpay--${trangThai}`} role="status" aria-live="polite">
      {trangThai === 'cho' && (
        <>
          <span className="ket-qua-vnpay__icon" aria-hidden="true"><LoadingOutlined className="quay" /></span>
          <h2>Đang xác nhận thanh toán</h2>
          <p className="mo-ta">Đang xác nhận với máy chủ...</p>
        </>
      )}
      {loi && (
        <>
          <span className="ket-qua-vnpay__icon" aria-hidden="true"><ExclamationCircleFilled /></span>
          <h2>Không xác nhận được kết quả</h2>
          <p className="thong-bao-loi" role="alert">{loi}</p>
        </>
      )}
      {ketQua && (
        <>
          <span className="ket-qua-vnpay__icon" aria-hidden="true">
            {thanhCong ? <CheckCircleFilled /> : <ExclamationCircleFilled />}
          </span>
          <h2>{thanhCong ? 'Thanh toán thành công' : 'Thanh toán chưa hoàn tất'}</h2>
          <p className={thanhCong ? 'thong-bao-ok' : 'thong-bao-loi'}>{ketQua.thongBao}</p>
          {ketQua.maHD && (
            <p className="mo-ta">
              Hóa đơn #{ketQua.maHD} · {dinhDangTien(ketQua.soTien)}
            </p>
          )}
        </>
      )}
      <button type="button" className="nut nut-chinh" onClick={onXong}>
        Về sơ đồ bàn <ArrowRightOutlined aria-hidden="true" />
      </button>
    </div>
  )
}
