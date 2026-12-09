import { useCallback, useEffect, useState } from 'react'
import { dinhDangTien, goiApi } from '../api'
import ThanhToan from './ThanhToan'

const TEN_TRANG_THAI_BEP = { CHO_LAM: 'Chờ làm', DANG_LAM: 'Đang làm', DA_XONG: 'Đã xong' }
const LOP_TRANG_THAI_BEP = { CHO_LAM: 'nhan nhan-vang', DANG_LAM: 'nhan nhan-do', DA_XONG: 'nhan nhan-xanh' }

// KAN-14: so do ban, mo ban, goi mon. KAN-16: nut thanh toan cho Thu ngan/Quan ly.
export default function SoDoBan({ nguoiDung }) {
  const [soDo, setSoDo] = useState([])
  const [monAn, setMonAn] = useState([])
  const [chon, setChon] = useState(null) // maBan dang chon
  const [hoaDon, setHoaDon] = useState(null)
  const [formMon, setFormMon] = useState({ maMon: '', soLuong: 1, ghiChu: '' })
  const [thongBao, setThongBao] = useState(null)
  const [dangThanhToan, setDangThanhToan] = useState(false)

  const duocThanhToan = ['QUAN_LY', 'THU_NGAN'].includes(nguoiDung.vaiTro)

  const taiSoDo = useCallback(() => goiApi('/so-do-ban').then(setSoDo), [])

  useEffect(() => {
    taiSoDo().catch((e) => setThongBao({ loi: e.message }))
    goiApi('/mon-an').then(setMonAn).catch(() => {})
    const t = setInterval(() => taiSoDo().catch(() => {}), 10000)
    return () => clearInterval(t)
  }, [taiSoDo])

  const banDangChon = soDo.find((b) => b.maBan === chon)

  // Doi ban dang chon (hoac ban vua doi trang thai) thi tai lai hoa don.
  useEffect(() => {
    setThongBao(null)
    if (banDangChon?.maHD) goiApi(`/hoa-don/${banDangChon.maHD}`).then(setHoaDon)
    else setHoaDon(null)
  }, [chon, banDangChon?.maHD])

  async function chay(hanhDong) {
    setThongBao(null)
    try {
      const kq = await hanhDong()
      await taiSoDo()
      return kq
    } catch (e) {
      setThongBao({ loi: e.message })
      return null
    }
  }

  async function moBan() {
    const hd = await chay(() => goiApi(`/ban/${chon}/mo-ban`, { method: 'POST' }))
    if (hd) setHoaDon(hd)
  }

  async function themMon(e) {
    e.preventDefault()
    const hd = await chay(() =>
      goiApi(`/hoa-don/${hoaDon.maHD}/mon`, {
        method: 'POST',
        body: { maMon: formMon.maMon ? Number(formMon.maMon) : null, soLuong: Number(formMon.soLuong), ghiChu: formMon.ghiChu },
      })
    )
    if (hd) {
      setHoaDon(hd)
      setFormMon({ maMon: '', soLuong: 1, ghiChu: '' })
      setThongBao({ ok: 'Đã gửi món xuống bếp' })
    }
  }

  async function xoaMon(dong) {
    const hd = await chay(() => goiApi(`/hoa-don/${hoaDon.maHD}/mon/${dong.id}`, { method: 'DELETE' }))
    if (hd) setHoaDon(hd)
  }

  async function huyBan() {
    if (!window.confirm('Hủy mở bàn này?')) return
    const ok = await chay(() => goiApi(`/hoa-don/${hoaDon.maHD}`, { method: 'DELETE' }))
    if (ok !== null) setHoaDon(null)
  }

  const khuVuc = [...new Map(soDo.map((b) => [b.maKV, b.tenKV])).entries()]

  return (
    <div className="luoi-so-do">
      <section>
        <div className="chu-thich">
          <span className="o-mau o-trong" /> Trống <span className="o-mau o-co-khach" /> Có khách
        </div>
        {khuVuc.map(([maKV, tenKV]) => (
          <div key={maKV} className="khu-vuc">
            <h3>{tenKV}</h3>
            <div className="luoi-ban">
              {soDo
                .filter((b) => b.maKV === maKV)
                .map((b) => (
                  <button
                    key={b.maBan}
                    className={`o-ban ${b.trangThai === 'TRONG' ? 'trong' : 'co-khach'} ${b.maBan === chon ? 'dang-chon' : ''}`}
                    onClick={() => setChon(b.maBan)}
                  >
                    <strong>{b.tenBan}</strong>
                    <span>{b.soGhe} ghế</span>
                    {b.maHD && <span>{dinhDangTien(b.tamTinh)}</span>}
                    {b.soMonChuaXong > 0 && <span className="nhan nhan-vang">{b.soMonChuaXong} món chờ</span>}
                  </button>
                ))}
            </div>
          </div>
        ))}
      </section>

      <aside className="the bang-goi-mon">
        {!banDangChon && <p className="mo-ta">Chọn một bàn trên sơ đồ.</p>}

        {banDangChon && !banDangChon.maHD && (
          <>
            <h2>{banDangChon.tenBan}</h2>
            <p className="mo-ta">
              {banDangChon.tenKV} · {banDangChon.soGhe} ghế · đang trống
            </p>
            <button className="nut nut-chinh" onClick={moBan}>
              Mở bàn
            </button>
          </>
        )}

        {banDangChon && hoaDon && (
          <>
            <h2>
              {hoaDon.tenBan} <span className="mo-ta">· HĐ #{hoaDon.maHD}</span>
            </h2>
            <p className="mo-ta">
              Mở lúc {new Date(hoaDon.gioVao).toLocaleTimeString('vi-VN')} · {hoaDon.nhanVienMo}
            </p>

            <form className="hang-cong-cu" onSubmit={themMon}>
              <label style={{ flex: 1, minWidth: 160 }}>
                Món
                <select value={formMon.maMon} onChange={(e) => setFormMon({ ...formMon, maMon: e.target.value })}>
                  <option value="">-- Chọn món --</option>
                  {monAn.map((m) => (
                    <option key={m.maMon} value={m.maMon}>
                      {m.tenMon} – {dinhDangTien(m.donGia)}
                    </option>
                  ))}
                </select>
              </label>
              <label>
                SL
                <input
                  type="number"
                  min="1"
                  max="50"
                  style={{ width: 64 }}
                  value={formMon.soLuong}
                  onChange={(e) => setFormMon({ ...formMon, soLuong: e.target.value })}
                />
              </label>
              <label style={{ flex: 1, minWidth: 120 }}>
                Ghi chú
                <input
                  placeholder="VD: ít cay"
                  value={formMon.ghiChu}
                  onChange={(e) => setFormMon({ ...formMon, ghiChu: e.target.value })}
                />
              </label>
              <button className="nut nut-chinh">Gọi món</button>
            </form>

            {thongBao?.loi && <p className="thong-bao-loi">{thongBao.loi}</p>}
            {thongBao?.ok && <p className="thong-bao-ok">{thongBao.ok}</p>}

            <table style={{ marginTop: 10 }}>
              <thead>
                <tr>
                  <th>Món</th>
                  <th className="so">SL</th>
                  <th className="so">Thành tiền</th>
                  <th>Bếp</th>
                  <th></th>
                </tr>
              </thead>
              <tbody>
                {hoaDon.chiTiet.map((d) => (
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
                        <button className="nut nut-do nut-nho" onClick={() => xoaMon(d)}>
                          Xóa
                        </button>
                      )}
                    </td>
                  </tr>
                ))}
                {hoaDon.chiTiet.length === 0 && (
                  <tr>
                    <td colSpan="5" className="mo-ta">
                      Chưa gọi món nào.
                    </td>
                  </tr>
                )}
              </tbody>
              <tfoot>
                <tr>
                  <th colSpan="2">Tạm tính</th>
                  <th className="so">{dinhDangTien(hoaDon.tamTinh)}</th>
                  <th colSpan="2"></th>
                </tr>
              </tfoot>
            </table>

            <div className="hang-cong-cu" style={{ marginTop: 14 }}>
              {hoaDon.chiTiet.length === 0 && (
                <button className="nut nut-phu" onClick={huyBan}>
                  Hủy mở bàn
                </button>
              )}
              {duocThanhToan && hoaDon.chiTiet.length > 0 && (
                <button className="nut nut-xanh" onClick={() => setDangThanhToan(true)}>
                  Thanh toán
                </button>
              )}
            </div>
          </>
        )}
      </aside>

      {dangThanhToan && hoaDon && (
        <ThanhToan
          hoaDon={hoaDon}
          onDong={() => setDangThanhToan(false)}
          onXong={() => {
            setDangThanhToan(false)
            setHoaDon(null)
            taiSoDo()
          }}
        />
      )}
    </div>
  )
}
