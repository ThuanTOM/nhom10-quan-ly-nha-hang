import { useEffect, useState } from 'react'
import { dinhDangTien, goiApi } from '../api'

const MON_TRONG = { tenMon: '', donGia: '', conBan: true }

// KAN-18: Quan ly them/sua/ngung ban mon an.
export default function ThucDon() {
  const [ds, setDs] = useState([])
  const [form, setForm] = useState(MON_TRONG)
  const [dangSua, setDangSua] = useState(null)
  const [timKiem, setTimKiem] = useState('')
  const [thongBao, setThongBao] = useState(null)

  const taiLai = async () => setDs(await goiApi('/mon-an/tat-ca'))

  useEffect(() => {
    taiLai().catch((e) => setThongBao({ loi: e.message }))
  }, [])

  async function chay(hanhDong, thanhCong) {
    setThongBao(null)
    try {
      const kq = await hanhDong()
      await taiLai()
      setThongBao({ ok: typeof thanhCong === 'function' ? thanhCong(kq) : thanhCong })
      return true
    } catch (e) {
      setThongBao({ loi: e.message })
      return false
    }
  }

  async function luu(e) {
    e.preventDefault()
    const body = { tenMon: form.tenMon, donGia: form.donGia === '' ? null : Number(form.donGia), conBan: form.conBan }
    const ok = dangSua
      ? await chay(() => goiApi(`/mon-an/${dangSua}`, { method: 'PUT', body }), 'Đã cập nhật món')
      : await chay(() => goiApi('/mon-an', { method: 'POST', body }), 'Đã thêm món')
    if (ok) huySua()
  }

  function batDauSua(m) {
    setDangSua(m.maMon)
    setForm({ tenMon: m.tenMon, donGia: String(m.donGia), conBan: m.conBan })
  }

  function huySua() {
    setDangSua(null)
    setForm(MON_TRONG)
  }

  function doiTrangThai(m) {
    chay(
      () => goiApi(`/mon-an/${m.maMon}`, { method: 'PUT', body: { ...m, conBan: !m.conBan } }),
      m.conBan ? `${m.tenMon}: ngừng bán` : `${m.tenMon}: bán lại`,
    )
  }

  function xoa(m) {
    if (window.confirm(`Xóa món ${m.tenMon}?`))
      chay(() => goiApi(`/mon-an/${m.maMon}`, { method: 'DELETE' }), (kq) => kq.thongBao)
  }

  const tu = timKiem.trim().toLowerCase()
  const hienThi = tu ? ds.filter((m) => m.tenMon.toLowerCase().includes(tu)) : ds

  return (
    <div className="the">
      <h2>Thực đơn</h2>
      <form className="hang-cong-cu" onSubmit={luu}>
        <label>
          Tên món
          <input value={form.tenMon} maxLength={100} onChange={(e) => setForm({ ...form, tenMon: e.target.value })} />
        </label>
        <label>
          Đơn giá (đồng)
          <input
            type="number"
            min="1000"
            step="1000"
            style={{ width: 140 }}
            value={form.donGia}
            onChange={(e) => setForm({ ...form, donGia: e.target.value })}
          />
        </label>
        <label className="o-chon">
          <input type="checkbox" checked={form.conBan} onChange={(e) => setForm({ ...form, conBan: e.target.checked })} />
          Đang bán
        </label>
        <button className="nut nut-chinh">{dangSua ? 'Lưu' : 'Thêm món'}</button>
        {dangSua && (
          <button type="button" className="nut nut-phu" onClick={huySua}>
            Hủy
          </button>
        )}
      </form>
      {thongBao?.loi && <p className="thong-bao-loi">{thongBao.loi}</p>}
      {thongBao?.ok && <p className="thong-bao-ok">{thongBao.ok}</p>}

      <div className="hang-cong-cu" style={{ marginTop: 14 }}>
        <label>
          Tìm món
          <input placeholder="Nhập tên món" value={timKiem} onChange={(e) => setTimKiem(e.target.value)} />
        </label>
        <span className="mo-ta">
          {ds.filter((m) => m.conBan).length} món đang bán / {ds.length} món
        </span>
      </div>
      <table>
        <thead>
          <tr>
            <th>Món</th>
            <th className="so">Đơn giá</th>
            <th>Trạng thái</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {hienThi.map((m) => (
            <tr key={m.maMon}>
              <td>{m.tenMon}</td>
              <td className="so">{dinhDangTien(m.donGia)}</td>
              <td>
                <span className={m.conBan ? 'nhan nhan-xanh' : 'nhan nhan-vang'}>{m.conBan ? 'Đang bán' : 'Ngừng bán'}</span>
              </td>
              <td className="so">
                <button className="nut nut-phu nut-nho" onClick={() => batDauSua(m)}>
                  Sửa
                </button>{' '}
                <button className="nut nut-phu nut-nho" onClick={() => doiTrangThai(m)}>
                  {m.conBan ? 'Ngừng bán' : 'Bán lại'}
                </button>{' '}
                <button className="nut nut-do nut-nho" onClick={() => xoa(m)}>
                  Xóa
                </button>
              </td>
            </tr>
          ))}
          {hienThi.length === 0 && (
            <tr>
              <td colSpan="4" className="mo-ta">
                Không có món nào.
              </td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  )
}
