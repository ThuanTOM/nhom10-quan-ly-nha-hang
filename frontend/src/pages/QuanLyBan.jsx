import { useEffect, useState } from 'react'
import { goiApi } from '../api'

const BAN_TRONG = { tenBan: '', soGhe: 4, maKV: '' }

// KAN-13: Quan ly them/sua/xoa khu vuc va ban.
export default function QuanLyBan() {
  const [khuVuc, setKhuVuc] = useState([])
  const [ban, setBan] = useState([])
  const [tenKVMoi, setTenKVMoi] = useState('')
  const [form, setForm] = useState(BAN_TRONG)
  const [dangSua, setDangSua] = useState(null)
  const [loc, setLoc] = useState('')
  const [thongBao, setThongBao] = useState(null)

  async function taiLai() {
    const [kv, b] = await Promise.all([goiApi('/khu-vuc'), goiApi('/ban')])
    setKhuVuc(kv)
    setBan(b)
  }

  useEffect(() => {
    taiLai().catch((e) => setThongBao({ loi: e.message }))
  }, [])

  async function chay(hanhDong, thanhCong) {
    setThongBao(null)
    try {
      await hanhDong()
      await taiLai()
      setThongBao({ ok: thanhCong })
      return true
    } catch (e) {
      setThongBao({ loi: e.message })
      return false
    }
  }

  async function themKhuVuc(e) {
    e.preventDefault()
    if (await chay(() => goiApi('/khu-vuc', { method: 'POST', body: { tenKV: tenKVMoi } }), 'Đã thêm khu vực')) {
      setTenKVMoi('')
    }
  }

  async function luuBan(e) {
    e.preventDefault()
    const body = { tenBan: form.tenBan, soGhe: Number(form.soGhe), maKV: form.maKV ? Number(form.maKV) : null }
    const ok = dangSua
      ? await chay(() => goiApi(`/ban/${dangSua}`, { method: 'PUT', body }), 'Đã cập nhật bàn')
      : await chay(() => goiApi('/ban', { method: 'POST', body }), 'Đã thêm bàn')
    if (ok) {
      setForm(BAN_TRONG)
      setDangSua(null)
    }
  }

  function batDauSua(b) {
    setDangSua(b.maBan)
    setForm({ tenBan: b.tenBan, soGhe: b.soGhe, maKV: String(b.maKV) })
  }

  function xoaBan(b) {
    if (window.confirm(`Xóa ${b.tenBan}?`)) chay(() => goiApi(`/ban/${b.maBan}`, { method: 'DELETE' }), `Đã xóa ${b.tenBan}`)
  }

  function xoaKhuVuc(kv) {
    if (window.confirm(`Xóa khu vực ${kv.tenKV}?`))
      chay(() => goiApi(`/khu-vuc/${kv.maKV}`, { method: 'DELETE' }), `Đã xóa khu vực ${kv.tenKV}`)
  }

  const banHienThi = loc ? ban.filter((b) => String(b.maKV) === loc) : ban

  return (
    <div className="luoi-2-cot">
      <section className="the">
        <h2>Khu vực</h2>
        <form className="hang-cong-cu" onSubmit={themKhuVuc}>
          <input placeholder="Tên khu vực mới" value={tenKVMoi} onChange={(e) => setTenKVMoi(e.target.value)} />
          <button className="nut nut-chinh">Thêm</button>
        </form>
        <table>
          <thead>
            <tr>
              <th>Khu vực</th>
              <th className="so">Số bàn</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            {khuVuc.map((kv) => (
              <tr key={kv.maKV}>
                <td>{kv.tenKV}</td>
                <td className="so">{ban.filter((b) => b.maKV === kv.maKV).length}</td>
                <td className="so">
                  <button className="nut nut-do nut-nho" onClick={() => xoaKhuVuc(kv)}>
                    Xóa
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>

      <section className="the">
        <h2>{dangSua ? 'Sửa bàn' : 'Thêm bàn'}</h2>
        <form className="hang-cong-cu" onSubmit={luuBan}>
          <label>
            Tên bàn
            <input value={form.tenBan} onChange={(e) => setForm({ ...form, tenBan: e.target.value })} />
          </label>
          <label>
            Số ghế
            <input
              type="number"
              min="1"
              max="20"
              style={{ width: 80 }}
              value={form.soGhe}
              onChange={(e) => setForm({ ...form, soGhe: e.target.value })}
            />
          </label>
          <label>
            Khu vực
            <select value={form.maKV} onChange={(e) => setForm({ ...form, maKV: e.target.value })}>
              <option value="">-- Chọn --</option>
              {khuVuc.map((kv) => (
                <option key={kv.maKV} value={kv.maKV}>
                  {kv.tenKV}
                </option>
              ))}
            </select>
          </label>
          <button className="nut nut-chinh">{dangSua ? 'Lưu' : 'Thêm bàn'}</button>
          {dangSua && (
            <button
              type="button"
              className="nut nut-phu"
              onClick={() => {
                setDangSua(null)
                setForm(BAN_TRONG)
              }}
            >
              Hủy
            </button>
          )}
        </form>
        {thongBao?.loi && <p className="thong-bao-loi">{thongBao.loi}</p>}
        {thongBao?.ok && <p className="thong-bao-ok">{thongBao.ok}</p>}

        <div className="hang-cong-cu" style={{ marginTop: 14 }}>
          <label>
            Lọc theo khu vực
            <select value={loc} onChange={(e) => setLoc(e.target.value)}>
              <option value="">Tất cả</option>
              {khuVuc.map((kv) => (
                <option key={kv.maKV} value={kv.maKV}>
                  {kv.tenKV}
                </option>
              ))}
            </select>
          </label>
        </div>
        <table>
          <thead>
            <tr>
              <th>Bàn</th>
              <th>Khu vực</th>
              <th className="so">Số ghế</th>
              <th>Trạng thái</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            {banHienThi.map((b) => (
              <tr key={b.maBan}>
                <td>{b.tenBan}</td>
                <td>{b.tenKV}</td>
                <td className="so">{b.soGhe}</td>
                <td>
                  <span className={b.trangThai === 'TRONG' ? 'nhan nhan-xanh' : 'nhan nhan-do'}>
                    {b.trangThai === 'TRONG' ? 'Trống' : 'Có khách'}
                  </span>
                </td>
                <td className="so">
                  <button className="nut nut-phu nut-nho" onClick={() => batDauSua(b)}>
                    Sửa
                  </button>{' '}
                  <button className="nut nut-do nut-nho" onClick={() => xoaBan(b)}>
                    Xóa
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </div>
  )
}
