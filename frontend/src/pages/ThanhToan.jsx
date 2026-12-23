import { useEffect, useRef, useState } from 'react'
import { CloseOutlined, ExclamationCircleFilled, PrinterOutlined } from '@ant-design/icons'
import { dinhDangTien, goiApi } from '../api'
import SecurePayButton from '../components/microkit/SecurePayButton.jsx'

const HINH_THUC = { TIEN_MAT: 'Tiền mặt', CHUYEN_KHOAN: 'Chuyển khoản', THE: 'Thẻ', VNPAY: 'VNPay' }

// KAN-16: hop thoai thanh toan: nhap giam gia, xem truoc tong tien, chon hinh thuc, xac nhan, in hoa don.
export default function ThanhToan({ hoaDon, onDong, onXong }) {
  const [giamGia, setGiamGia] = useState(0)
  const [hinhThuc, setHinhThuc] = useState('TIEN_MAT')
  const [bangTinh, setBangTinh] = useState(null)
  const [loi, setLoi] = useState('')
  const [daThanhToan, setDaThanhToan] = useState(null)
  const [dangGui, setDangGui] = useState(false)
  const [coVnPay, setCoVnPay] = useState(false)
  const hopRef = useRef(null)

  // KAN-22: chi cho chon VNPay khi may chu da cau hinh ma TMN + chuoi bi mat.
  useEffect(() => {
    goiApi('/vnpay/cau-hinh')
      .then((c) => setCoVnPay(c.daCauHinh))
      .catch(() => setCoVnPay(false))
  }, [])

  useEffect(() => {
    setLoi('')
    const t = setTimeout(() => {
      goiApi(`/hoa-don/${hoaDon.maHD}/tam-tinh?giamGia=${Number(giamGia) || 0}`)
        .then(setBangTinh)
        .catch((e) => setLoi(e.message))
    }, 250)
    return () => clearTimeout(t)
  }, [giamGia, hoaDon.maHD])

  // Khoa cuon nen, dua focus vao hop thoai va tra focus khi dong.
  useEffect(() => {
    const truoc = document.activeElement
    const overflowCu = document.body.style.overflow
    document.body.style.overflow = 'hidden'
    hopRef.current?.focus()
    return () => {
      document.body.style.overflow = overflowCu
      if (truoc instanceof HTMLElement) truoc.focus()
    }
  }, [])

  async function xacNhan() {
    setDangGui(true)
    setLoi('')
    try {
      if (hinhThuc === 'VNPAY') {
        const { url } = await goiApi(`/hoa-don/${hoaDon.maHD}/vnpay?giamGia=${Number(giamGia) || 0}`, { method: 'POST' })
        window.location.href = url // chuyen sang trang VNPay; VNPay tra ve /vnpay-ket-qua
        return
      }
      const hd = await goiApi(`/hoa-don/${hoaDon.maHD}/thanh-toan`, {
        method: 'POST',
        body: { giamGiaPhanTram: Number(giamGia) || 0, hinhThuc },
      })
      setDaThanhToan(hd)
    } catch (e) {
      setLoi(e.message)
    } finally {
      setDangGui(false)
    }
  }

  function dong() {
    if (dangGui) return
    if (daThanhToan) onXong()
    else onDong()
  }

  function xuLyPhim(e) {
    if (e.key === 'Escape') {
      e.stopPropagation()
      dong()
      return
    }
    if (e.key !== 'Tab') return
    const hop = hopRef.current
    if (!hop) return
    const ds = Array.from(
      hop.querySelectorAll('button:not(:disabled), input:not(:disabled), select:not(:disabled), [href], [tabindex]:not([tabindex="-1"])'),
    ).filter((el) => el.offsetParent !== null)
    if (ds.length === 0) {
      e.preventDefault()
      return
    }
    const dau = ds[0]
    const cuoi = ds[ds.length - 1]
    if (e.shiftKey && (document.activeElement === dau || document.activeElement === hop)) {
      e.preventDefault()
      cuoi.focus()
    } else if (!e.shiftKey && document.activeElement === cuoi) {
      e.preventDefault()
      dau.focus()
    }
  }

  const hd = daThanhToan || hoaDon
  const bt = daThanhToan
    ? {
        tamTinh: hd.tamTinh,
        tienGiam: hd.tienGiam,
        tienVat: hd.tienVat,
        tongTien: hd.tongTien,
        giamGiaPhanTram: hd.giamGiaPhanTram,
        vatPhanTram: bangTinh?.vatPhanTram,
      }
    : bangTinh

  return (
    <div
      className="nen-mo"
      onMouseDown={(e) => {
        if (e.target === e.currentTarget) dong()
      }}
    >
      <div
        ref={hopRef}
        className="the hop-thoai"
        role="dialog"
        aria-modal="true"
        aria-labelledby="thanh-toan-tieu-de"
        tabIndex={-1}
        onKeyDown={xuLyPhim}
      >
        <div className="the-dau khong-in">
          <h2 id="thanh-toan-tieu-de">{daThanhToan ? 'Hóa đơn thanh toán' : 'Thanh toán'}</h2>
          <button type="button" className="nut-mat-khau" onClick={dong} disabled={dangGui} aria-label="Đóng hộp thoại">
            <CloseOutlined aria-hidden="true" />
          </button>
        </div>

        <div className="hoa-don-in">
          <div className="hoa-don-dau">
            <h3>{daThanhToan ? 'HÓA ĐƠN THANH TOÁN' : 'Chi tiết hóa đơn'}</h3>
            <p className="mo-ta">
              Nhà hàng Nhóm 10 · {hd.tenBan} · HĐ #{hd.maHD}
              {daThanhToan && (
                <>
                  <br />
                  {new Date(hd.gioRa).toLocaleString('vi-VN')} · Thu ngân: {hd.thuNgan} · {HINH_THUC[hd.hinhThucThanhToan]}
                </>
              )}
            </p>
          </div>

          <div className="bang-cuon">
            <table>
              <thead>
                <tr>
                  <th>Món</th>
                  <th className="so">SL</th>
                  <th className="so">Đơn giá</th>
                  <th className="so">Thành tiền</th>
                </tr>
              </thead>
              <tbody>
                {hd.chiTiet.map((d) => (
                  <tr key={d.id}>
                    <td>{d.tenMon}</td>
                    <td className="so">{d.soLuong}</td>
                    <td className="so">{dinhDangTien(d.donGia)}</td>
                    <td className="so">{dinhDangTien(d.thanhTien)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>

          {bt && (
            <table className="bang-tong">
              <tbody>
                <tr>
                  <td>Tạm tính</td>
                  <td className="so">{dinhDangTien(bt.tamTinh)}</td>
                </tr>
                <tr>
                  <td>Giảm giá ({bt.giamGiaPhanTram}%)</td>
                  <td className="so">− {dinhDangTien(bt.tienGiam)}</td>
                </tr>
                <tr>
                  <td>VAT{bt.vatPhanTram !== undefined ? ` (${bt.vatPhanTram}%)` : ''}</td>
                  <td className="so">{dinhDangTien(bt.tienVat)}</td>
                </tr>
                <tr className="dong-tong">
                  <td>Tổng cộng</td>
                  <td className="so">{dinhDangTien(bt.tongTien)}</td>
                </tr>
              </tbody>
            </table>
          )}
        </div>

        {!daThanhToan && (
          <div className="thanh-toan-dieu-khien khong-in">
            <label htmlFor="thanh-toan-giam-gia">
              Giảm giá (%)
              <input
                id="thanh-toan-giam-gia"
                type="number"
                min="0"
                max="50"
                value={giamGia}
                onChange={(e) => setGiamGia(e.target.value)}
              />
            </label>
            <label htmlFor="thanh-toan-hinh-thuc">
              Hình thức
              <select id="thanh-toan-hinh-thuc" value={hinhThuc} onChange={(e) => setHinhThuc(e.target.value)}>
                {Object.entries(HINH_THUC).map(([k, v]) => (
                  <option key={k} value={k} disabled={k === 'VNPAY' && !coVnPay}>
                    {k === 'VNPAY' ? (coVnPay ? 'VNPay (trực tuyến)' : 'VNPay (chưa cấu hình)') : v}
                  </option>
                ))}
              </select>
            </label>
          </div>
        )}

        {loi && (
          <p className="thong-bao-loi khong-in" role="alert" style={{ marginTop: 12 }}>
            <ExclamationCircleFilled aria-hidden="true" />
            <span>{loi}</span>
          </p>
        )}

        <div className="hang-cong-cu hang-cong-cu--cuoi khong-in hop-thoai__chan">
          {daThanhToan ? (
            <>
              <button type="button" className="nut nut-phu" onClick={() => window.print()}>
                <PrinterOutlined aria-hidden="true" /> In hóa đơn
              </button>
              <button type="button" className="nut nut-chinh" onClick={onXong}>
                Xong
              </button>
            </>
          ) : (
            <>
              <button type="button" className="nut nut-phu" onClick={onDong} disabled={dangGui}>
                Hủy
              </button>
              <SecurePayButton
                processing={dangGui}
                disabled={!bangTinh}
                onClick={xacNhan}
                processingLabel={hinhThuc === 'VNPAY' ? 'Đang chuyển VNPay...' : 'Đang thanh toán...'}
              >
                {hinhThuc === 'VNPAY' ? 'Chuyển sang VNPay' : 'Xác nhận thanh toán'}
              </SecurePayButton>
            </>
          )}
        </div>
      </div>
    </div>
  )
}
