import { useEffect, useState } from 'react'
import { dinhDangTien, goiApi } from '../api'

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
    <div className="nen-mo" role="dialog" aria-modal="true">
      <div className="the hop-thoai">
        <div className="hoa-don-in">
          <h2 style={{ textAlign: 'center' }}>{daThanhToan ? 'HÓA ĐƠN THANH TOÁN' : 'Thanh toán'}</h2>
          <p className="mo-ta" style={{ textAlign: 'center' }}>
            Nhà hàng Nhóm 10 · {hd.tenBan} · HĐ #{hd.maHD}
            {daThanhToan && (
              <>
                <br />
                {new Date(hd.gioRa).toLocaleString('vi-VN')} · Thu ngân: {hd.thuNgan} · {HINH_THUC[hd.hinhThucThanhToan]}
              </>
            )}
          </p>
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
          <div className="hang-cong-cu" style={{ marginTop: 12 }}>
            <label>
              Giảm giá (%)
              <input
                type="number"
                min="0"
                max="50"
                style={{ width: 90 }}
                value={giamGia}
                onChange={(e) => setGiamGia(e.target.value)}
              />
            </label>
            <label>
              Hình thức
              <select value={hinhThuc} onChange={(e) => setHinhThuc(e.target.value)}>
                {Object.entries(HINH_THUC).map(([k, v]) => (
                  <option key={k} value={k} disabled={k === 'VNPAY' && !coVnPay}>
                    {k === 'VNPAY' ? (coVnPay ? 'VNPay (trực tuyến)' : 'VNPay (chưa cấu hình)') : v}
                  </option>
                ))}
              </select>
            </label>
          </div>
        )}
        {loi && <p className="thong-bao-loi">{loi}</p>}

        <div className="hang-cong-cu khong-in" style={{ justifyContent: 'flex-end', marginTop: 12, marginBottom: 0 }}>
          {daThanhToan ? (
            <>
              <button className="nut nut-phu" onClick={() => window.print()}>
                In hóa đơn
              </button>
              <button className="nut nut-chinh" onClick={onXong}>
                Xong
              </button>
            </>
          ) : (
            <>
              <button className="nut nut-phu" onClick={onDong}>
                Hủy
              </button>
              <button className="nut nut-xanh" onClick={xacNhan} disabled={dangGui || !bangTinh}>
                {dangGui ? 'Đang xử lý...' : hinhThuc === 'VNPAY' ? 'Chuyển sang VNPay' : 'Xác nhận thanh toán'}
              </button>
            </>
          )}
        </div>
      </div>
    </div>
  )
}
