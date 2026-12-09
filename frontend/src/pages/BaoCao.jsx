import { useEffect, useState } from 'react'
import { dinhDangTien, goiApi } from '../api'

const isoNgay = (d) => {
  const z = new Date(d.getTime() - d.getTimezoneOffset() * 60000)
  return z.toISOString().slice(0, 10)
}
const hienNgay = (s) => s.split('-').reverse().join('/')

// KAN-17: bao cao doanh thu theo ngay va mon ban chay (chi Quan ly).
export default function BaoCao() {
  const homNay = new Date()
  const [tuNgay, setTuNgay] = useState(isoNgay(new Date(homNay.getTime() - 6 * 86400000)))
  const [denNgay, setDenNgay] = useState(isoNgay(homNay))
  const [bc, setBc] = useState(null)
  const [loi, setLoi] = useState('')

  async function xem(e) {
    e?.preventDefault()
    setLoi('')
    try {
      setBc(await goiApi(`/bao-cao/doanh-thu?tuNgay=${tuNgay}&denNgay=${denNgay}`))
    } catch (err) {
      setLoi(err.message)
      setBc(null)
    }
  }

  useEffect(() => {
    xem()
    // chi tai lan dau; cac lan sau bam "Xem bao cao"
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  const maxNgay = bc ? Math.max(1, ...bc.theoNgay.map((d) => Number(d.doanhThu))) : 1

  return (
    <div className="the">
      <h2>Báo cáo doanh thu</h2>
      <form className="hang-cong-cu" onSubmit={xem}>
        <label>
          Từ ngày
          <input type="date" value={tuNgay} onChange={(e) => setTuNgay(e.target.value)} />
        </label>
        <label>
          Đến ngày
          <input type="date" value={denNgay} onChange={(e) => setDenNgay(e.target.value)} />
        </label>
        <button className="nut nut-chinh">Xem báo cáo</button>
      </form>
      {loi && <p className="thong-bao-loi">{loi}</p>}

      {bc && (
        <>
          <div className="luoi-chi-so">
            <div className="chi-so">
              <span>Tổng doanh thu</span>
              <strong>{dinhDangTien(bc.tongDoanhThu)}</strong>
            </div>
            <div className="chi-so">
              <span>Số hóa đơn</span>
              <strong>{bc.soHoaDon}</strong>
            </div>
            <div className="chi-so">
              <span>Trung bình / hóa đơn</span>
              <strong>{dinhDangTien(bc.trungBinhHoaDon)}</strong>
            </div>
          </div>

          <h3>Doanh thu theo ngày (đồng)</h3>
          <div className="bieu-do">
            {bc.theoNgay.map((d) => (
              <div key={d.ngay} className="cot-bieu-do" title={`${hienNgay(d.ngay)}: ${dinhDangTien(d.doanhThu)}`}>
                <span className="gia-tri">{Number(d.doanhThu) > 0 ? new Intl.NumberFormat('vi-VN').format(d.doanhThu) : ''}</span>
                <div className="thanh" style={{ height: `${(Number(d.doanhThu) / maxNgay) * 100}%` }} />
                <span className="nhan-truc">{hienNgay(d.ngay).slice(0, 5)}</span>
              </div>
            ))}
          </div>

          <div className="luoi-2-cot" style={{ marginTop: 16 }}>
            <section>
              <h3>Chi tiết theo ngày</h3>
              <table>
                <thead>
                  <tr>
                    <th>Ngày</th>
                    <th className="so">Số hóa đơn</th>
                    <th className="so">Doanh thu (đồng)</th>
                  </tr>
                </thead>
                <tbody>
                  {bc.theoNgay.map((d) => (
                    <tr key={d.ngay}>
                      <td>{hienNgay(d.ngay)}</td>
                      <td className="so">{d.soHoaDon}</td>
                      <td className="so">{new Intl.NumberFormat('vi-VN').format(d.doanhThu)}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </section>
            <section>
              <h3>Món bán chạy</h3>
              <table>
                <thead>
                  <tr>
                    <th>#</th>
                    <th>Món</th>
                    <th className="so">Số phần</th>
                    <th className="so">Tiền món (đồng)</th>
                  </tr>
                </thead>
                <tbody>
                  {bc.monBanChay.map((m, i) => (
                    <tr key={m.tenMon}>
                      <td>{i + 1}</td>
                      <td>{m.tenMon}</td>
                      <td className="so">{m.soLuong}</td>
                      <td className="so">{new Intl.NumberFormat('vi-VN').format(m.doanhThu)}</td>
                    </tr>
                  ))}
                  {bc.monBanChay.length === 0 && (
                    <tr>
                      <td colSpan="4" className="mo-ta">
                        Chưa có hóa đơn đã thanh toán trong khoảng này.
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
            </section>
          </div>
        </>
      )}
    </div>
  )
}
