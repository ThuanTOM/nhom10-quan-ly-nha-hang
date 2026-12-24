import { useEffect, useState } from 'react'
import {
  BarChartOutlined, DollarOutlined, ExclamationCircleFilled, FileTextOutlined, ReloadOutlined, RiseOutlined, TrophyOutlined,
} from '@ant-design/icons'
import { dinhDangTien, goiApi } from '../api'
import BieuDoDoanhThu from '../components/BieuDoDoanhThu.jsx'
import CountUpNumber from '../components/microkit/CountUpNumber.jsx'
import GlidePillTabs from '../components/microkit/GlidePillTabs.jsx'
import SkeletonReveal, { SkeletonBlock } from '../components/microkit/SkeletonReveal.jsx'

const isoNgay = (d) => {
  const z = new Date(d.getTime() - d.getTimezoneOffset() * 60000)
  return z.toISOString().slice(0, 10)
}
const hienNgay = (s) => s.split('-').reverse().join('/')
const soGon = (n) => {
  const v = Number(n) || 0
  if (v <= 0) return ''
  return new Intl.NumberFormat('vi-VN', { notation: 'compact', maximumFractionDigits: 1 }).format(v)
}
const soNguyen = (n) => new Intl.NumberFormat('vi-VN').format(Math.round(n))

const PRESET = [
  { key: '7', label: '7 ngày' },
  { key: '30', label: '30 ngày' },
  { key: 'tuy-chinh', label: 'Tùy chọn' },
]

const KHUNG_BC = (
  <div className="sk-bao-cao" aria-hidden="true">
    <div className="sk-luoi-3">
      {[0, 1, 2].map((i) => (
        <div key={i} className="sk-the">
          <SkeletonBlock width="55%" height={12} />
          <SkeletonBlock width="75%" height={30} />
          <SkeletonBlock width="90%" height={12} />
        </div>
      ))}
    </div>
    <div className="sk-the">
      <SkeletonBlock width="30%" height={20} />
      <SkeletonBlock width="100%" height={240} />
    </div>
  </div>
)

// KAN-17: bao cao doanh thu theo ngay va mon ban chay (chi Quan ly).
export default function BaoCao() {
  const homNay = new Date()
  const [tuNgay, setTuNgay] = useState(isoNgay(new Date(homNay.getTime() - 6 * 86400000)))
  const [denNgay, setDenNgay] = useState(isoNgay(homNay))
  const [preset, setPreset] = useState('7')
  const [bc, setBc] = useState(null)
  const [dangTai, setDangTai] = useState(true)
  const [loi, setLoi] = useState('')

  async function taiBaoCao(tu, den) {
    setDangTai(true)
    setLoi('')
    try {
      setBc(await goiApi(`/bao-cao/doanh-thu?tuNgay=${tu}&denNgay=${den}`))
    } catch (err) {
      setLoi(err.message)
      setBc(null)
    } finally {
      setDangTai(false)
    }
  }

  useEffect(() => {
    taiBaoCao(tuNgay, denNgay)
    // chi tai lan dau; cac lan sau bam preset hoac "Xem bao cao"
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  function chonPreset(k) {
    setPreset(k)
    if (k === 'tuy-chinh') return
    const soNgay = Number(k)
    const nay = new Date()
    const tu = isoNgay(new Date(nay.getTime() - (soNgay - 1) * 86400000))
    const den = isoNgay(nay)
    setTuNgay(tu)
    setDenNgay(den)
    taiBaoCao(tu, den)
  }

  function xem(e) {
    e.preventDefault()
    setPreset('tuy-chinh')
    taiBaoCao(tuNgay, denNgay)
  }

  return (
    <div className="bao-cao">
      <section className="the" aria-labelledby="bc-loc-tieu-de">
        <div className="the-dau">
          <div>
            <h2 id="bc-loc-tieu-de">Khoảng thời gian</h2>
            <p className="mo-ta">
              {hienNgay(tuNgay)} – {hienNgay(denNgay)}
            </p>
          </div>
          <span className="chi-so__icon" aria-hidden="true"><BarChartOutlined /></span>
        </div>
        <div className="bao-cao__loc">
          <GlidePillTabs
            options={PRESET}
            value={preset}
            onChange={chonPreset}
            ariaLabel="Chọn nhanh khoảng thời gian"
            idPrefix="bc-preset"
          />
          <form className="hang-cong-cu bao-cao__ngay" onSubmit={xem}>
            <label htmlFor="bc-tu-ngay">
              Từ ngày
              <input
                id="bc-tu-ngay"
                type="date"
                value={tuNgay}
                max={denNgay || undefined}
                onChange={(e) => {
                  setTuNgay(e.target.value)
                  setPreset('tuy-chinh')
                }}
                required
              />
            </label>
            <label htmlFor="bc-den-ngay">
              Đến ngày
              <input
                id="bc-den-ngay"
                type="date"
                value={denNgay}
                min={tuNgay || undefined}
                onChange={(e) => {
                  setDenNgay(e.target.value)
                  setPreset('tuy-chinh')
                }}
                required
              />
            </label>
            <button type="submit" className="nut nut-chinh" disabled={dangTai}>
              <BarChartOutlined aria-hidden="true" /> Xem báo cáo
            </button>
          </form>
        </div>
      </section>

      {loi && (
        <div className="thong-bao-loi" role="alert" style={{ alignItems: 'center', justifyContent: 'space-between', flexWrap: 'wrap' }}>
          <span style={{ display: 'inline-flex', alignItems: 'center', gap: 8 }}>
            <ExclamationCircleFilled aria-hidden="true" /> {loi}
          </span>
          <button type="button" className="nut nut-phu nut-nho" onClick={() => taiBaoCao(tuNgay, denNgay)}>
            <ReloadOutlined aria-hidden="true" /> Thử lại
          </button>
        </div>
      )}

      <SkeletonReveal loading={dangTai} skeleton={KHUNG_BC}>
        {bc && (
          <div className="bao-cao__ket-qua">
            <div className="luoi-chi-so">
              <div className="chi-so chi-so--chinh">
                <div className="chi-so__dau">
                  <span className="chi-so__nhan">Tổng doanh thu</span>
                  <span className="chi-so__icon" aria-hidden="true"><DollarOutlined /></span>
                </div>
                <strong className="chi-so__gia-tri">
                  <CountUpNumber value={Number(bc.tongDoanhThu) || 0} format={(n) => dinhDangTien(Math.round(n))} />
                </strong>
                <span className="chi-so__phu">
                  {hienNgay(tuNgay)} – {hienNgay(denNgay)}
                </span>
              </div>

              <div className="chi-so">
                <div className="chi-so__dau">
                  <span className="chi-so__nhan">Số hóa đơn</span>
                  <span className="chi-so__icon" aria-hidden="true"><FileTextOutlined /></span>
                </div>
                <strong className="chi-so__gia-tri">
                  <CountUpNumber value={Number(bc.soHoaDon) || 0} format={soNguyen} />
                </strong>
                <span className="chi-so__phu">Hóa đơn đã thanh toán</span>
              </div>

              <div className="chi-so">
                <div className="chi-so__dau">
                  <span className="chi-so__nhan">Trung bình / hóa đơn</span>
                  <span className="chi-so__icon" aria-hidden="true"><RiseOutlined /></span>
                </div>
                <strong className="chi-so__gia-tri">
                  <CountUpNumber value={Number(bc.trungBinhHoaDon) || 0} format={(n) => dinhDangTien(Math.round(n))} />
                </strong>
                <span className="chi-so__phu">Doanh thu chia cho số hóa đơn</span>
              </div>
            </div>

            <section className="the" aria-labelledby="bc-bieu-do-tieu-de">
              <div className="the-dau">
                <div>
                  <h3 id="bc-bieu-do-tieu-de">Doanh thu theo ngày</h3>
                  <p className="mo-ta">Đơn vị đồng · đã trừ giảm giá, đã gồm VAT</p>
                </div>
                <span className="nhan nhan-vang">{bc.soHoaDon} hóa đơn</span>
              </div>
              {bc.theoNgay.length === 0 ? (
                <div className="trang-rong trang-rong--nho">Chưa có dữ liệu doanh thu trong khoảng này.</div>
              ) : (
                <BieuDoDoanhThu
                  duLieu={bc.theoNgay}
                  nhanTruc={(d) => hienNgay(d.ngay).slice(0, 5)}
                  nhanGiaTri={soGon}
                  dinhDangChiTiet={(d) => `${hienNgay(d.ngay)}: ${dinhDangTien(d.doanhThu)} · ${d.soHoaDon} hóa đơn`}
                  moTa={`Biểu đồ doanh thu từ ${hienNgay(tuNgay)} đến ${hienNgay(denNgay)}, tổng ${dinhDangTien(bc.tongDoanhThu)}`}
                />
              )}
            </section>

            <div className="luoi-2-cot">
              <section className="the" aria-labelledby="bc-ngay-tieu-de">
                <div className="the-dau">
                  <h3 id="bc-ngay-tieu-de">Chi tiết theo ngày</h3>
                </div>
                {bc.theoNgay.length === 0 ? (
                  <div className="trang-rong trang-rong--nho">Chưa có dữ liệu theo ngày.</div>
                ) : (
                  <div className="bang-cuon">
                    <table>
                      <caption className="an-doc">Doanh thu và số hóa đơn theo từng ngày</caption>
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
                            <td className="so">{soNguyen(d.doanhThu)}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}
              </section>

              <section className="the" aria-labelledby="bc-mon-tieu-de">
                <div className="the-dau">
                  <div>
                    <h3 id="bc-mon-tieu-de">Món bán chạy</h3>
                    <p className="mo-ta">Tính theo giá món, chưa trừ giảm giá, chưa gồm VAT</p>
                  </div>
                  <span className="chi-so__icon" aria-hidden="true"><TrophyOutlined /></span>
                </div>
                {bc.monBanChay.length === 0 ? (
                  <div className="trang-rong trang-rong--nho">
                    Chưa có hóa đơn đã thanh toán trong khoảng này.
                  </div>
                ) : (
                  <div className="bang-cuon">
                    <table>
                      <caption className="an-doc">Các món bán chạy theo số phần và doanh thu</caption>
                      <thead>
                        <tr>
                          <th className="so">#</th>
                          <th>Món</th>
                          <th className="so">Số phần</th>
                          <th className="so">Doanh thu (đồng)</th>
                        </tr>
                      </thead>
                      <tbody>
                        {bc.monBanChay.map((m, i) => (
                          <tr key={m.tenMon}>
                            <td className="so">{i + 1}</td>
                            <td>{m.tenMon}</td>
                            <td className="so">{m.soLuong}</td>
                            <td className="so">{soNguyen(m.doanhThu)}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                )}
              </section>
            </div>
          </div>
        )}
      </SkeletonReveal>
    </div>
  )
}
