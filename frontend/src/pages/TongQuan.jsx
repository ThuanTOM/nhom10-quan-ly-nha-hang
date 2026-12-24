import { useCallback, useEffect, useState } from 'react'
import { ExclamationCircleFilled } from '@ant-design/icons'
import { dinhDangTien, goiApi } from '../api'
import BieuDoDoanhThu from '../components/BieuDoDoanhThu.jsx'
import RevenueCard from '../components/RevenueCard/RevenueCard.jsx'
import {
  ChevronRightIcon, QuickAreaTableIcon, QuickKitchenDisplayIcon, QuickMenuClocheIcon,
  QuickRevenueReportIcon, QuickStaffIcon, QuickTableLayoutIcon,
} from '../components/icons/DashboardIcons.jsx'
import { RefreshIcon, TableLayoutIcon, TopSellersIcon } from '../components/icons/RestaurantIcons.jsx'
import { RefreshButton } from '../components/RefreshButton.jsx'
import CountUpNumber from '../components/microkit/CountUpNumber.jsx'
import SkeletonReveal, { SkeletonBlock } from '../components/microkit/SkeletonReveal.jsx'
import cardHoaDon from '../components/icons/cards/2nd_card.svg'
import cardBan from '../components/icons/cards/3rd_card.svg'
import cardMon from '../components/icons/cards/4th_card.svg'
import '../components/DashboardUpgrade.css'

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
// So sanh doanh thu ngay moi nhat voi ngay lien truoc; thieu moc thi khong hien ty le.
const tinhTangTruongNgay = (theoNgay) => {
  if (!Array.isArray(theoNgay) || theoNgay.length < 2) return null
  const cuoi = Number(theoNgay[theoNgay.length - 1]?.doanhThu) || 0
  const truoc = Number(theoNgay[theoNgay.length - 2]?.doanhThu) || 0
  if (truoc <= 0) return null
  return ((cuoi - truoc) / truoc) * 100
}

const THAO_TAC = [
  { key: 'so-do-ban', ten: 'Sơ đồ bàn', icon: QuickTableLayoutIcon },
  { key: 'bao-cao', ten: 'Báo cáo doanh thu', icon: QuickRevenueReportIcon },
  { key: 'thuc-don', ten: 'Thực đơn', icon: QuickMenuClocheIcon },
  { key: 'quan-ly-ban', ten: 'Quản lý khu vực & bàn', icon: QuickAreaTableIcon },
  { key: 'nhan-vien', ten: 'Nhân viên', icon: QuickStaffIcon },
  { key: 'bep', ten: 'Màn hình bếp', icon: QuickKitchenDisplayIcon },
]

const KHUNG_CHO = (
  <div className="sk-tong-quan" aria-hidden="true">
    <div className="sk-luoi">
      {[0, 1, 2, 3].map((i) => (
        <div key={i} className="sk-the">
          <SkeletonBlock width="55%" height={12} />
          <SkeletonBlock width="75%" height={30} />
          <SkeletonBlock width="90%" height={12} />
        </div>
      ))}
    </div>
    <div className="sk-luoi-2">
      <div className="sk-the">
        <SkeletonBlock width="40%" height={20} />
        <SkeletonBlock width="100%" height={220} />
      </div>
      <div className="sk-the">
        <SkeletonBlock width="60%" height={20} />
        {[0, 1, 2, 3].map((i) => (
          <SkeletonBlock key={i} width="100%" height={40} />
        ))}
      </div>
    </div>
  </div>
)

// Dashboard quan ly: so lieu that tu bao cao doanh thu, so do ban, thuc don va bep.
export default function TongQuan({ onDieuHuong }) {
  const [duLieu, setDuLieu] = useState(null)
  const [dangTai, setDangTai] = useState(true)
  const [loi, setLoi] = useState('')

  const tai = useCallback(async (imLang = false) => {
    if (!imLang) {
      setDangTai(true)
      setLoi('')
    }
    const homNay = new Date()
    const tuNgay = isoNgay(new Date(homNay.getTime() - 6 * 86400000))
    const denNgay = isoNgay(homNay)
    try {
      const [bc, soDo, monAn, monCho] = await Promise.all([
        goiApi(`/bao-cao/doanh-thu?tuNgay=${tuNgay}&denNgay=${denNgay}`),
        goiApi('/so-do-ban'),
        goiApi('/mon-an/tat-ca'),
        goiApi('/bep/mon-cho'),
      ])
      setDuLieu({ bc, soDo, monAn, monCho, tuNgay, denNgay })
      setLoi('')
    } catch (e) {
      if (!imLang) setLoi(e.message)
    } finally {
      if (!imLang) setDangTai(false)
    }
  }, [])

  useEffect(() => {
    tai()
    const timer = setInterval(() => {
      if (!document.hidden) tai(true)
    }, 10000)
    return () => clearInterval(timer)
  }, [tai])

  if (!duLieu && !dangTai && loi) {
    return (
      <div className="the the--dinh trang-thai-loi" role="alert">
        <ExclamationCircleFilled aria-hidden="true" style={{ fontSize: 28, color: 'var(--q-red)' }} />
        <h2>Không tải được tổng quan</h2>
        <p className="thong-bao-loi">{loi}</p>
        <button type="button" className="nut nut-phu" onClick={() => tai()}>
          <RefreshIcon size={16} aria-hidden="true" /> Thử lại
        </button>
      </div>
    )
  }

  const { bc, soDo, monAn, monCho, tuNgay, denNgay } = duLieu || {}
  const soBanHoatDong = soDo ? soDo.filter((b) => b.maHD).length : 0
  const soBanTrong = soDo ? soDo.length - soBanHoatDong : 0
  const monDangBan = monAn ? monAn.filter((m) => m.conBan).length : 0
  const monChoLam = monCho ? monCho.filter((m) => m.trangThaiBep === 'CHO_LAM').length : 0
  const monDangLam = monCho ? monCho.filter((m) => m.trangThaiBep === 'DANG_LAM').length : 0
  const theoNgay = bc?.theoNgay || []
  const monBanChay = (bc?.monBanChay || []).slice(0, 5)
  const maxMon = Math.max(1, ...monBanChay.map((m) => Number(m.soLuong) || 0))
  const donDangMo = soDo
    ? soDo.filter((b) => b.maHD).sort((a, b) => Number(b.tamTinh) - Number(a.tamTinh))
    : []
  // Uu tien ty le API tra ve; neu thieu thi tinh tu doanh thu theo ngay.
  const tyLeTangTruong = [bc?.phanTramThayDoi, bc?.tyLeThayDoi, bc?.phanTram].find(
    (v) => v !== undefined && v !== null && v !== '' && Number.isFinite(Number(v)),
  )
  const growth = tyLeTangTruong === undefined
    ? tinhTangTruongNgay(theoNgay)
    : Number(tyLeTangTruong)
  const chartData = theoNgay.length >= 2 ? theoNgay.map((d) => Number(d.doanhThu) || 0) : null
  const trendText = growth === null
    ? undefined
    : `${growth > 0 ? '+' : ''}${new Intl.NumberFormat('vi-VN', { maximumFractionDigits: 1 }).format(growth)}%`

  return (
    <div className="tong-quan">
      <div className="bep-tong-quan tong-quan__dau">
        <p className="mo-ta">
          Dữ liệu thật từ báo cáo doanh thu, sơ đồ bàn, thực đơn và bếp · 7 ngày gần nhất
        </p>
        <RefreshButton
          onClick={() => tai()}
          loading={dangTai && Boolean(duLieu)}
          disabled={dangTai}
        />
      </div>

      {loi && duLieu && (
        <p className="thong-bao-loi" role="alert">
          <ExclamationCircleFilled aria-hidden="true" /> <span>{loi}</span>
        </p>
      )}

      <SkeletonReveal loading={!duLieu && dangTai} skeleton={KHUNG_CHO}>
        {duLieu && (
          <>
            <div className="luoi-chi-so">
              <RevenueCard
                revenue={dinhDangTien(bc.tongDoanhThu)}
                dateRange={`${hienNgay(tuNgay)} - ${hienNgay(denNgay)}`}
                trendText={trendText}
                showTrend={growth !== null}
                chartData={chartData}
                isNegative={growth !== null && growth < 0}
              />

              <article className="chi-so chi-so--nang-cap chi-so--hoa-don">
                <img src={cardHoaDon} alt="" aria-hidden="true" className="chi-so__nen" draggable="false" />
                <span className="chi-so__nhan">Hóa đơn đã thanh toán</span>
                <strong className="chi-so__gia-tri">
                  <CountUpNumber value={Number(bc.soHoaDon) || 0} format={soNguyen} />
                </strong>
                <span className="chi-so__phu">Trung bình {dinhDangTien(bc.trungBinhHoaDon)} / hóa đơn</span>
              </article>

              <article className="chi-so chi-so--nang-cap chi-so--ban">
                <img src={cardBan} alt="" aria-hidden="true" className="chi-so__nen" draggable="false" />
                <span className="chi-so__nhan">Bàn đang hoạt động</span>
                <strong className="chi-so__gia-tri">
                  <CountUpNumber value={soBanHoatDong} format={soNguyen} />
                  <span className="chi-so__tong">/{soDo.length}</span>
                </strong>
                <span className="chi-so__phu">{soBanTrong} bàn đang trống</span>
              </article>

              <article className="chi-so chi-so--nang-cap chi-so--mon-ban">
                <img src={cardMon} alt="" aria-hidden="true" className="chi-so__nen" draggable="false" />
                <span className="chi-so__nhan">Món đang bán</span>
                <strong className="chi-so__gia-tri">
                  <CountUpNumber value={monDangBan} format={soNguyen} />
                  <span className="chi-so__tong">/{monAn.length}</span>
                </strong>
                <span className="chi-so__phu">
                  {monChoLam} món chờ làm · {monDangLam} đang làm
                </span>
              </article>
            </div>

            <div className="tong-quan__luoi">
              <div className="tong-quan__cot">
                <section className="the the--bieu-do" aria-labelledby="tq-doanh-thu-tieu-de">
                  <div className="the-dau">
                    <div>
                      <h3 id="tq-doanh-thu-tieu-de">Doanh thu theo ngày</h3>
                      <p className="mo-ta">7 ngày gần nhất · đơn vị đồng · đã trừ giảm giá, đã gồm VAT</p>
                    </div>
                    <span className="nhan nhan-vang">{bc.soHoaDon} hóa đơn</span>
                  </div>
                  {theoNgay.length === 0 ? (
                    <div className="trang-rong trang-rong--nho">Chưa có dữ liệu doanh thu.</div>
                  ) : (
                    <BieuDoDoanhThu
                      duLieu={theoNgay}
                      nhanTruc={(d) => hienNgay(d.ngay).slice(0, 5)}
                      nhanGiaTri={soGon}
                      dinhDangChiTiet={(d) => `${hienNgay(d.ngay)}: ${dinhDangTien(d.doanhThu)} · ${d.soHoaDon} hóa đơn`}
                      moTa={`Biểu đồ doanh thu 7 ngày, tổng ${dinhDangTien(bc.tongDoanhThu)}`}
                    />
                  )}
                </section>

                <section className="the the--don-mo" aria-labelledby="tq-don-mo-tieu-de">
                  <div className="the-dau">
                    <div>
                      <h3 id="tq-don-mo-tieu-de">Đơn đang mở</h3>
                      <p className="mo-ta">Bàn có hóa đơn chưa thanh toán, lấy từ sơ đồ bàn.</p>
                    </div>
                    <span className="nhan nhan-vang">{donDangMo.length} bàn</span>
                  </div>
                  {donDangMo.length === 0 ? (
                    <div className="trang-rong trang-rong--nho">Hiện không có bàn nào đang mở.</div>
                  ) : (
                    <div className="the-cuon">
                      <ul className="ds-don-mo">
                        {donDangMo.map((b) => (
                          <li
                            key={b.maBan}
                            className={`dong-don${b.soMonChuaXong > 0 ? '' : ' dong-don--khong-cho'}`}
                          >
                            <span className="dong-don__icon" aria-hidden="true">
                              <TableLayoutIcon size={20} strokeWidth={2.3} />
                            </span>
                            <div className="dong-don__ten">
                              <strong>{b.tenBan}</strong>
                              <span className="mo-ta">
                                {b.tenKV} · {b.soGhe} ghế · HĐ #{b.maHD}
                              </span>
                            </div>
                            {b.soMonChuaXong > 0 && (
                              <span className="nhan nhan-xanh">{b.soMonChuaXong} món chờ</span>
                            )}
                            <span className="dong-don__tien">{dinhDangTien(b.tamTinh)}</span>
                            <button
                              type="button"
                              className="nut nut-phu nut-nho nut-xem-ban"
                              onClick={() => onDieuHuong?.('so-do-ban')}
                            >
                              Xem bàn
                            </button>
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </section>
              </div>

              <div className="tong-quan__cot">
                <section className="du-quick-panel" aria-labelledby="tq-thao-tac-tieu-de">
                  <h2 id="tq-thao-tac-tieu-de" className="du-quick-panel__title">Thao tác nhanh</h2>
                  <div className="du-quick-list">
                    {THAO_TAC.map(({ key, ten, icon: Icon }) => (
                      <button
                        key={key}
                        type="button"
                        className="du-quick-btn"
                        onClick={() => onDieuHuong?.(key)}
                      >
                        <span className="du-quick-btn__left">
                          <span className="du-quick-btn__icon" aria-hidden="true">
                            <Icon size={20} />
                          </span>
                          <span className="du-quick-btn__label">{ten}</span>
                        </span>
                        <ChevronRightIcon size={16} className="du-quick-btn__chevron" />
                      </button>
                    ))}
                  </div>
                </section>

                <section className="the the--ban-chay" aria-labelledby="tq-ban-chay-tieu-de">
                  <div className="the-dau">
                    <div>
                      <h3 id="tq-ban-chay-tieu-de">Món bán chạy</h3>
                      <p className="mo-ta">Theo số phần trong 7 ngày · tiền chưa gồm VAT</p>
                    </div>
                    <span className="chi-so__icon" aria-hidden="true">
                      <TopSellersIcon size={22} strokeWidth={2.2} />
                    </span>
                  </div>
                  {monBanChay.length === 0 ? (
                    <div className="trang-rong trang-rong--nho">Chưa có món nào được bán trong 7 ngày qua.</div>
                  ) : (
                    <ol className="ds-xep-hang">
                      {monBanChay.map((m, i) => (
                        <li key={m.tenMon} className="hang-mon">
                          <span className="hang-mon__hang" aria-hidden="true">{i + 1}</span>
                          <div className="hang-mon__giua">
                            <span className="hang-mon__ten">{m.tenMon}</span>
                            <div className="hang-mon__nen">
                              <div
                                className="hang-mon__thanh"
                                style={{
                                  width: `${Math.max(4, Math.min(100, (Number(m.soLuong) / maxMon) * 100))}%`,
                                }}
                              />
                            </div>
                          </div>
                          <div className="hang-mon__so">
                            <strong>{m.soLuong} phần</strong>
                            <span>{dinhDangTien(m.doanhThu)}</span>
                          </div>
                        </li>
                      ))}
                    </ol>
                  )}
                </section>
              </div>
            </div>
          </>
        )}
      </SkeletonReveal>
    </div>
  )
}
