import { useCallback, useEffect, useState } from 'react'
import {
  CreditCardOutlined, ExclamationCircleFilled, PlusOutlined, ReloadOutlined, TableOutlined,
} from '@ant-design/icons'
import { dinhDangTien, goiApi } from '../api'
import CompleteButton from '../components/microkit/CompleteButton.jsx'
import RollingNumberStepper from '../components/microkit/RollingNumberStepper.jsx'
import { SkeletonBlock } from '../components/microkit/SkeletonReveal.jsx'
import { useToast } from '../components/microkit/toastContext.js'
import ThanhToan from './ThanhToan'

const TEN_TRANG_THAI_BEP = { CHO_LAM: 'Chờ làm', DANG_LAM: 'Đang làm', DA_XONG: 'Đã xong' }
const LOP_TRANG_THAI_BEP = { CHO_LAM: 'nhan nhan-vang', DANG_LAM: 'nhan nhan-trung', DA_XONG: 'nhan nhan-xanh' }

// KAN-14: so do ban, mo ban, goi mon. KAN-16: nut thanh toan cho Thu ngan/Quan ly.
export default function SoDoBan({ nguoiDung }) {
  const toast = useToast()
  const [soDo, setSoDo] = useState([])
  const [dangTai, setDangTai] = useState(true)
  const [loiTai, setLoiTai] = useState('')
  const [monAn, setMonAn] = useState([])
  const [chon, setChon] = useState(null) // maBan dang chon
  const [hoaDon, setHoaDon] = useState(null)
  const [dangTaiHoaDon, setDangTaiHoaDon] = useState(false)
  const [loiHoaDon, setLoiHoaDon] = useState('')
  const [formMon, setFormMon] = useState({ maMon: '', soLuong: 1, ghiChu: '' })
  const [dangMoBan, setDangMoBan] = useState(false)
  const [dangGoiMon, setDangGoiMon] = useState(false)
  const [dangXoaMon, setDangXoaMon] = useState(null)
  // Giu rieng hoa don dang thanh toan: thu tien xong ban thanh TRONG, so do tu lam moi khong duoc lam mat hop thoai.
  const [hoaDonThanhToan, setHoaDonThanhToan] = useState(null)

  const duocThanhToan = ['QUAN_LY', 'THU_NGAN'].includes(nguoiDung.vaiTro)

  const taiSoDo = useCallback(
    () =>
      goiApi('/so-do-ban').then((ds) => {
        setSoDo(ds)
        setLoiTai('')
      }),
    [],
  )

  useEffect(() => {
    let huy = false
    taiSoDo()
      .catch((e) => {
        if (!huy) setLoiTai(e.message)
      })
      .finally(() => {
        if (!huy) setDangTai(false)
      })
    goiApi('/mon-an').then(setMonAn).catch(() => {})
    const t = setInterval(() => {
      if (document.hidden) return
      taiSoDo().catch(() => {})
    }, 10000)
    return () => {
      huy = true
      clearInterval(t)
    }
  }, [taiSoDo])

  const banDangChon = soDo.find((b) => b.maBan === chon)
  const maHDChon = banDangChon?.maHD
  const hoaDonXem = banDangChon && hoaDon && hoaDon.maHD === banDangChon.maHD ? hoaDon : null

  // Doi ban dang chon (hoac ban vua doi trang thai) thi tai lai hoa don.
  useEffect(() => {
    let huy = false
    setLoiHoaDon('')
    if (!maHDChon) {
      setHoaDon(null)
      setDangTaiHoaDon(false)
      return undefined
    }
    setDangTaiHoaDon(true)
    goiApi(`/hoa-don/${maHDChon}`)
      .then((hd) => {
        if (!huy) setHoaDon(hd)
      })
      .catch((e) => {
        if (!huy) {
          setHoaDon(null)
          setLoiHoaDon(e.message)
          toast.baoLoi(e.message)
        }
      })
      .finally(() => {
        if (!huy) setDangTaiHoaDon(false)
      })
    return () => {
      huy = true
    }
  }, [maHDChon, toast])

  function thuLaiSoDo() {
    setDangTai(true)
    taiSoDo()
      .catch((e) => setLoiTai(e.message))
      .finally(() => setDangTai(false))
  }

  function thuLaiHoaDon() {
    if (!maHDChon) return
    setDangTaiHoaDon(true)
    setLoiHoaDon('')
    goiApi(`/hoa-don/${maHDChon}`)
      .then(setHoaDon)
      .catch((e) => {
        setHoaDon(null)
        setLoiHoaDon(e.message)
        toast.baoLoi(e.message)
      })
      .finally(() => setDangTaiHoaDon(false))
  }

  async function chay(hanhDong, thanhCong) {
    try {
      const kq = await hanhDong()
      await taiSoDo()
      if (thanhCong) toast.thanhCong(thanhCong)
      return { ok: true, kq }
    } catch (e) {
      toast.baoLoi(e.message)
      return { ok: false, kq: null }
    }
  }

  async function moBan() {
    setDangMoBan(true)
    const { ok, kq } = await chay(() => goiApi(`/ban/${chon}/mo-ban`, { method: 'POST' }), 'Đã mở bàn')
    setDangMoBan(false)
    if (ok && kq) setHoaDon(kq)
  }

  async function themMon(e) {
    e.preventDefault()
    setDangGoiMon(true)
    const { ok, kq } = await chay(
      () =>
        goiApi(`/hoa-don/${hoaDonXem.maHD}/mon`, {
          method: 'POST',
          body: {
            maMon: formMon.maMon ? Number(formMon.maMon) : null,
            soLuong: Number(formMon.soLuong),
            ghiChu: formMon.ghiChu,
          },
        }),
      'Đã gửi món xuống bếp',
    )
    setDangGoiMon(false)
    if (ok && kq) {
      setHoaDon(kq)
      setFormMon({ maMon: '', soLuong: 1, ghiChu: '' })
    }
  }

  async function xoaMon(dong) {
    setDangXoaMon(dong.id)
    const { ok, kq } = await chay(
      () => goiApi(`/hoa-don/${hoaDonXem.maHD}/mon/${dong.id}`, { method: 'DELETE' }),
      'Đã xóa món khỏi hóa đơn',
    )
    setDangXoaMon(null)
    if (ok && kq) setHoaDon(kq)
  }

  async function huyBan() {
    if (!window.confirm('Hủy mở bàn này?')) return
    const { ok } = await chay(() => goiApi(`/hoa-don/${hoaDonXem.maHD}`, { method: 'DELETE' }), 'Đã hủy mở bàn')
    if (ok) setHoaDon(null)
  }

  const khuVuc = [...new Map(soDo.map((b) => [b.maKV, b.tenKV])).entries()]

  return (
    <div className="luoi-so-do">
      <section aria-label="Sơ đồ bàn">
        <div className="chu-thich">
          <span className="chu-thich__muc"><span className="o-mau o-trong" /> Trống</span>
          <span className="chu-thich__muc"><span className="o-mau o-co-khach" /> Có khách</span>
        </div>

        {dangTai && (
          <div className="luoi-ban" aria-hidden="true">
            {Array.from({ length: 8 }).map((_, i) => (
              <SkeletonBlock key={i} width="100%" height={100} />
            ))}
          </div>
        )}

        {!dangTai && loiTai && (
          <div className="trang-rong" role="alert">
            <ExclamationCircleFilled aria-hidden="true" />
            <strong>Không tải được sơ đồ bàn</strong>
            <span>{loiTai}</span>
            <button type="button" className="nut nut-phu nut-nho" onClick={thuLaiSoDo}>
              <ReloadOutlined aria-hidden="true" /> Thử lại
            </button>
          </div>
        )}

        {!dangTai && !loiTai && khuVuc.length === 0 && (
          <div className="trang-rong">
            <TableOutlined aria-hidden="true" />
            <strong>Chưa có bàn nào</strong>
            <span>Quản lý có thể thêm khu vực và bàn trong mục Quản lý bàn.</span>
          </div>
        )}

        {!dangTai && !loiTai && khuVuc.map(([maKV, tenKV]) => (
          <div key={maKV} className="khu-vuc">
            <h3 className="khu-vuc__ten">{tenKV}</h3>
            <div className="luoi-ban">
              {soDo
                .filter((b) => b.maKV === maKV)
                .map((b) => {
                  const coKhach = b.trangThai !== 'TRONG'
                  return (
                    <button
                      key={b.maBan}
                      type="button"
                      className={`o-ban ${coKhach ? 'co-khach' : 'trong'} ${b.maBan === chon ? 'dang-chon' : ''}`}
                      onClick={() => setChon(b.maBan)}
                      aria-pressed={b.maBan === chon}
                    >
                      <strong>{b.tenBan}</strong>
                      <span className="o-ban__meta">{b.soGhe} ghế</span>
                      {b.maHD && <span className="o-ban__tien">{dinhDangTien(b.tamTinh)}</span>}
                      {b.soMonChuaXong > 0 && <span className="nhan nhan-vang">{b.soMonChuaXong} món chờ</span>}
                    </button>
                  )
                })}
            </div>
          </div>
        ))}
      </section>

      <aside className="the bang-goi-mon" aria-label="Chi tiết bàn">
        {!banDangChon && (
          <div className="trang-rong">
            <TableOutlined aria-hidden="true" />
            <strong>Chọn một bàn</strong>
            <span>Chọn một bàn trên sơ đồ để mở bàn hoặc gọi món.</span>
          </div>
        )}

        {banDangChon && !banDangChon.maHD && (
          <>
            <div className="the-dau">
              <div>
                <h3>{banDangChon.tenBan}</h3>
                <p className="mo-ta">
                  {banDangChon.tenKV} · {banDangChon.soGhe} ghế · đang trống
                </p>
              </div>
              <span className="nhan nhan-xanh">Trống</span>
            </div>
            <CompleteButton
              variant="chinh"
              loading={dangMoBan}
              loadingText="Đang mở bàn..."
              className="nut-rong"
              onClick={moBan}
            >
              <PlusOutlined aria-hidden="true" /> Mở bàn
            </CompleteButton>
          </>
        )}

        {banDangChon?.maHD && hoaDonXem && (
          <>
            <div className="the-dau">
              <div>
                <h3>{hoaDonXem.tenBan}</h3>
                <p className="mo-ta">
                  HĐ #{hoaDonXem.maHD} · mở lúc {new Date(hoaDonXem.gioVao).toLocaleTimeString('vi-VN')} ·{' '}
                  {hoaDonXem.nhanVienMo}
                </p>
              </div>
              <span className="nhan nhan-vang">Có khách</span>
            </div>

            <form className="form-goi-mon" onSubmit={themMon}>
              <div className="form-goi-mon__hang">
                <label htmlFor="goi-mon-ma">
                  Món
                  <select
                    id="goi-mon-ma"
                    value={formMon.maMon}
                    onChange={(e) => setFormMon({ ...formMon, maMon: e.target.value })}
                    required
                  >
                    <option value="">-- Chọn món --</option>
                    {monAn.map((m) => (
                      <option key={m.maMon} value={m.maMon}>
                        {m.tenMon} – {dinhDangTien(m.donGia)}
                      </option>
                    ))}
                  </select>
                </label>
                <RollingNumberStepper
                  value={Number(formMon.soLuong) || 1}
                  onChange={(v) => setFormMon({ ...formMon, soLuong: v })}
                  min={1}
                  max={50}
                  label="SL"
                  srLabel="Số lượng món"
                />
              </div>
              <label htmlFor="goi-mon-ghi-chu">
                Ghi chú
                <input
                  id="goi-mon-ghi-chu"
                  placeholder="VD: ít cay"
                  maxLength={200}
                  value={formMon.ghiChu}
                  onChange={(e) => setFormMon({ ...formMon, ghiChu: e.target.value })}
                />
              </label>
              <CompleteButton type="submit" variant="chinh" loading={dangGoiMon} loadingText="Đang gửi món..." className="nut-rong">
                Gọi món
              </CompleteButton>
            </form>

            <div className="bang-cuon">
              <table>
                <thead>
                  <tr>
                    <th>Món</th>
                    <th className="so">SL</th>
                    <th className="so">Thành tiền</th>
                    <th>Bếp</th>
                    <th><span className="an-doc">Thao tác</span></th>
                  </tr>
                </thead>
                <tbody>
                  {hoaDonXem.chiTiet.map((d) => (
                    <tr key={d.id}>
                      <td>
                        {d.tenMon}
                        {d.ghiChu && <div className="ghi-chu">{d.ghiChu}</div>}
                      </td>
                      <td className="so">{d.soLuong}</td>
                      <td className="so">{dinhDangTien(d.thanhTien)}</td>
                      <td>
                        <span className={LOP_TRANG_THAI_BEP[d.trangThaiBep]}>{TEN_TRANG_THAI_BEP[d.trangThaiBep]}</span>
                      </td>
                      <td className="so">
                        {d.trangThaiBep === 'CHO_LAM' && (
                          <button
                            type="button"
                            className="nut nut-do nut-nho"
                            onClick={() => xoaMon(d)}
                            disabled={dangXoaMon === d.id}
                          >
                            {dangXoaMon === d.id ? 'Đang xóa...' : 'Xóa'}
                          </button>
                        )}
                      </td>
                    </tr>
                  ))}
                  {hoaDonXem.chiTiet.length === 0 && (
                    <tr>
                      <td colSpan="5" className="mo-ta">Chưa gọi món nào.</td>
                    </tr>
                  )}
                </tbody>
                <tfoot>
                  <tr>
                    <th colSpan="2">Tạm tính</th>
                    <th className="so">{dinhDangTien(hoaDonXem.tamTinh)}</th>
                    <th colSpan="2"></th>
                  </tr>
                </tfoot>
              </table>
            </div>

            <div className="hang-cong-cu hang-cong-cu--cuoi" style={{ marginTop: 16 }}>
              {hoaDonXem.chiTiet.length === 0 && (
                <button type="button" className="nut nut-phu" onClick={huyBan}>
                  Hủy mở bàn
                </button>
              )}
              {duocThanhToan && hoaDonXem.chiTiet.length > 0 && (
                <button type="button" className="nut nut-chinh" onClick={() => setHoaDonThanhToan(hoaDonXem)}>
                  <CreditCardOutlined aria-hidden="true" /> Thanh toán
                </button>
              )}
            </div>
          </>
        )}

        {banDangChon?.maHD && !hoaDonXem && dangTaiHoaDon && (
          <div className="ds-mon-bep" aria-hidden="true">
            <SkeletonBlock width="60%" height={22} />
            <SkeletonBlock width="100%" height={44} />
            <SkeletonBlock width="100%" height={132} />
          </div>
        )}

        {banDangChon?.maHD && !hoaDonXem && !dangTaiHoaDon && loiHoaDon && (
          <div className="trang-rong" role="alert">
            <ExclamationCircleFilled aria-hidden="true" />
            <strong>Không tải được hóa đơn</strong>
            <span>{loiHoaDon}</span>
            <button type="button" className="nut nut-phu nut-nho" onClick={thuLaiHoaDon}>
              <ReloadOutlined aria-hidden="true" /> Thử lại
            </button>
          </div>
        )}
      </aside>

      {hoaDonThanhToan && (
        <ThanhToan
          hoaDon={hoaDonThanhToan}
          onDong={() => setHoaDonThanhToan(null)}
          onXong={() => {
            setHoaDonThanhToan(null)
            setHoaDon(null)
            taiSoDo().catch(() => {})
            toast.thanhCong('Đã thanh toán hóa đơn')
          }}
        />
      )}
    </div>
  )
}
