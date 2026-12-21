import { useCallback, useEffect, useState } from 'react'
import {
  AppstoreOutlined, ArrowRightOutlined, BarChartOutlined, DollarOutlined, ExclamationCircleFilled,
  FileTextOutlined, FireOutlined, ReadOutlined, ReloadOutlined, TableOutlined, TeamOutlined, TrophyOutlined,
} from '@ant-design/icons'
import { dinhDangTien, goiApi } from '../api'
import BieuDoDoanhThu from '../components/BieuDoDoanhThu.jsx'
import CountUpNumber from '../components/microkit/CountUpNumber.jsx'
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

const THAO_TAC = [
  { key: 'so-do-ban', ten: 'Sơ đồ bàn', icon: AppstoreOutlined },
  { key: 'bao-cao', ten: 'Báo cáo doanh thu', icon: BarChartOutlined },
  { key: 'thuc-don', ten: 'Thực đơn', icon: ReadOutlined },
  { key: 'quan-ly-ban', ten: 'Quản lý khu vực & bàn', icon: TableOutlined },
  { key: 'nhan-vien', ten: 'Nhân viên', icon: TeamOutlined },
  { key: 'bep', ten: 'Màn hình bếp', icon: FireOutlined },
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

  const tai = useCallback(async () => {
    setDangTai(true)
    setLoi('')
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
      setLoi(e.message)
    } finally {
      setDangTai(false)
    }
  }, [])

  useEffect(() => {
    tai()
  }, [tai])

  if (!duLieu && !dangTai && loi) {
    return (
      <div className="the the--dinh trang-thai-loi" role="alert">
        <ExclamationCircleFilled aria-hidden="true" style={{ fontSize: 28, color: 'var(--q-red)' }} />
        <h2>Không tải được tổng quan</h2>
        <p className="thong-bao-loi">{loi}</p>
        <button type="button" className="nut nut-phu" onClick={tai}>
          <ReloadOutlined aria-hidden="true" /> Thử lại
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

  return (
    <div className="tong-quan">
      <div className="bep-tong-quan">
        <p className="mo-ta">
          Dữ liệu thật từ báo cáo doanh thu, sơ đồ bàn, thực đơn và bếp · 7 ngày gần nhất
        </p>
        <button type="button" className="nut nut-phu nut-nho" onClick={tai} disabled={dangTai}>
          <ReloadOutlined aria-hidden="true" /> {dangTai && duLieu ? 'Đang làm mới...' : 'Làm mới'}
        </button>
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
              <div className="chi-so chi-so--chinh">
                <div className="chi-so__dau">
                  <span className="chi-so__nhan">Doanh thu 7 ngày</span>
                  <span className="chi-so__icon" aria-hidden="true"><DollarOutlined /></span>
                </div>
                <strong className="chi-so__gia-tri">
                  <CountUpNumber
                    value={Number(bc.tongDoanhThu) || 0}
                    format={(n) => dinhDangTien(Math.round(n))}
                  />
                </strong>
                <span className="chi-so__phu">
                  {hienNgay(tuNgay)} – {hienNgay(denNgay)}
                </span>
              </div>

              <div className="chi-so">
                <div className="chi-so__dau">
                  <span className="chi-so__nhan">Hóa đơn đã thanh toán</span>
                  <span className="chi-so__icon" aria-hidden="true"><FileTextOutlined /></span>
                </div>
                <strong className="chi-so__gia-tri">
                  <CountUpNumber value={Number(bc.soHoaDon) || 0} format={soNguyen} />
                </strong>
                <span className="chi-so__phu">Trung bình {dinhDangTien(bc.trungBinhHoaDon)} / hóa đơn</span>
              </div>

              <div className="chi-so">
                <div className="chi-so__dau">
                  <span className="chi-so__nhan">Bàn đang hoạt động</span>
                  <span className="chi-so__icon" aria-hidden="true"><TableOutlined /></span>
                </div>
                <strong className="chi-so__gia-tri">
                  <CountUpNumber value={soBanHoatDong} format={soNguyen} />
                  <span className="chi-so__tong">/{soDo.length}</span>
                </strong>
                <span className="chi-so__phu">{soBanTrong} bàn đang trống</span>
              </div>

              <div className="chi-so">
                <div className="chi-so__dau">
                  <span className="chi-so__nhan">Món đang bán</span>
                  <span className="chi-so__icon" aria-hidden="true"><ReadOutlined /></span>
                </div>
                <strong className="chi-so__gia-tri">
                  <CountUpNumber value={monDangBan} format={soNguyen} />
                  <span className="chi-so__tong">/{monAn.length}</span>
                </strong>
                <span className="chi-so__phu">
                  {monChoLam} món chờ làm · {monDangLam} đang làm
                </span>
              </div>
            </div>

            <div className="tong-quan__luoi">
              <div className="tong-quan__cot">
                <section className="the">
                  <div className="the-dau">
                    <div>
                      <h3>Doanh thu theo ngày</h3>
                      <p className="mo-ta">7 ngày gần nhất · đơn vị đồng</p>
                    </div>
                    <span className="nhan nhan-cyan">{bc.soHoaDon} hóa đơn</span>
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

                <section className="the">
                  <div className="the-dau">
                    <div>
                      <h3>Đơn đang mở</h3>
                      <p className="mo-ta">Bàn có hóa đơn chưa thanh toán, lấy từ sơ đồ bàn.</p>
                    </div>
                    <span className="nhan nhan-cyan">{donDangMo.length} bàn</span>
                  </div>
                  {donDangMo.length === 0 ? (
                    <div className="trang-rong trang-rong--nho">Hiện không có bàn nào đang mở.</div>
                  ) : (
                    <div className="the-cuon">
                      <ul className="ds-don-mo">
                        {donDangMo.map((b) => (
                          <li key={b.maBan} className="dong-don">
                            <div className="dong-don__ten">
                              <strong>{b.tenBan}</strong>
                              <span className="mo-ta">
                                {b.tenKV} · {b.soGhe} ghế · HĐ #{b.maHD}
                              </span>
                            </div>
                            {b.soMonChuaXong > 0 && (
                              <span className="nhan nhan-cyan">{b.soMonChuaXong} món chờ</span>
                            )}
                            <span className="dong-don__tien">{dinhDangTien(b.tamTinh)}</span>
                            <button
                              type="button"
                              className="nut nut-phu nut-nho"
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
                <section className="the">
                  <div className="the-dau">
                    <h3>Thao tác nhanh</h3>
                  </div>
                  <div className="the-nhanh">
                    {THAO_TAC.map(({ key, ten, icon: Icon }) => (
                      <button
                        key={key}
                        type="button"
                        className="nut-nhanh"
                        onClick={() => onDieuHuong?.(key)}
                      >
                        <span className="nut-nhanh__icon" aria-hidden="true"><Icon /></span>
                        <span className="nut-nhanh__ten">{ten}</span>
                        <span className="nut-nhanh__mui" aria-hidden="true"><ArrowRightOutlined /></span>
                      </button>
                    ))}
                  </div>
                </section>

                <section className="the">
                  <div className="the-dau">
                    <div>
                      <h3>Món bán chạy</h3>
                      <p className="mo-ta">Theo số phần trong 7 ngày</p>
                    </div>
                    <span className="chi-so__icon" aria-hidden="true"><TrophyOutlined /></span>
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
