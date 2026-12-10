import { useEffect, useState } from 'react'
import { goiApi } from '../api'

const VAI_TRO = { QUAN_LY: 'Quản lý', THU_NGAN: 'Thu ngân', PHUC_VU: 'Phục vụ', BEP: 'Bếp' }
const FORM_TRONG = { tenDangNhap: '', matKhau: '', hoTen: '', vaiTro: 'PHUC_VU', hoatDong: true }

// KAN-19: Quan ly nhan vien va tai khoan (chi Quan ly).
export default function NhanVien({ nguoiDung }) {
  const [ds, setDs] = useState([])
  const [form, setForm] = useState(FORM_TRONG)
  const [dangSua, setDangSua] = useState(null)
  const [thongBao, setThongBao] = useState(null)

  const taiLai = async () => setDs(await goiApi('/nhan-vien'))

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

  async function luu(e) {
    e.preventDefault()
    const ok = dangSua
      ? await chay(
          () =>
            goiApi(`/nhan-vien/${dangSua.maNV}`, {
              method: 'PUT',
              body: { hoTen: form.hoTen, vaiTro: form.vaiTro, hoatDong: form.hoatDong },
            }),
          `Đã cập nhật ${form.hoTen}`,
        )
      : await chay(() => goiApi('/nhan-vien', { method: 'POST', body: form }), `Đã tạo tài khoản ${form.tenDangNhap}`)
    if (ok) huySua()
  }

  function batDauSua(nv) {
    setDangSua(nv)
    setForm({ ...FORM_TRONG, hoTen: nv.hoTen, vaiTro: nv.vaiTro, hoatDong: nv.hoatDong })
  }

  function huySua() {
    setDangSua(null)
    setForm(FORM_TRONG)
  }

  function doiKhoa(nv) {
    const hanhDong = nv.hoatDong ? 'Khóa' : 'Mở khóa'
    if (!window.confirm(`${hanhDong} tài khoản ${nv.tenDangNhap}?`)) return
    chay(
      () =>
        goiApi(`/nhan-vien/${nv.maNV}`, {
          method: 'PUT',
          body: { hoTen: nv.hoTen, vaiTro: nv.vaiTro, hoatDong: !nv.hoatDong },
        }),
      `Đã ${hanhDong.toLowerCase()} ${nv.tenDangNhap}`,
    )
  }

  function datLaiMatKhau(nv) {
    const mk = window.prompt(`Mật khẩu mới cho ${nv.tenDangNhap} (tối thiểu 6 ký tự):`)
    if (mk === null) return
    chay(
      () => goiApi(`/nhan-vien/${nv.maNV}/mat-khau`, { method: 'PUT', body: { matKhauMoi: mk } }),
      `Đã đặt lại mật khẩu cho ${nv.tenDangNhap}`,
    )
  }

  const laChinhMinh = (nv) => nv.tenDangNhap === nguoiDung?.tenDangNhap

  return (
    <div className="the">
      <h2>Nhân viên</h2>
      <form className="hang-cong-cu" onSubmit={luu}>
        {dangSua ? (
          <label>
            Tên đăng nhập
            <input value={dangSua.tenDangNhap} disabled style={{ width: 150 }} />
          </label>
        ) : (
          <>
            <label>
              Tên đăng nhập
              <input
                value={form.tenDangNhap}
                maxLength={50}
                style={{ width: 150 }}
                onChange={(e) => setForm({ ...form, tenDangNhap: e.target.value })}
              />
            </label>
            <label>
              Mật khẩu
              <input
                type="password"
                autoComplete="new-password"
                value={form.matKhau}
                style={{ width: 140 }}
                onChange={(e) => setForm({ ...form, matKhau: e.target.value })}
              />
            </label>
          </>
        )}
        <label>
          Họ tên
          <input value={form.hoTen} maxLength={100} onChange={(e) => setForm({ ...form, hoTen: e.target.value })} />
        </label>
        <label>
          Vai trò
          <select
            value={form.vaiTro}
            disabled={dangSua && laChinhMinh(dangSua)}
            onChange={(e) => setForm({ ...form, vaiTro: e.target.value })}
          >
            {Object.entries(VAI_TRO).map(([k, v]) => (
              <option key={k} value={k}>
                {v}
              </option>
            ))}
          </select>
        </label>
        <button className="nut nut-chinh">{dangSua ? 'Lưu' : 'Tạo tài khoản'}</button>
        {dangSua && (
          <button type="button" className="nut nut-phu" onClick={huySua}>
            Hủy
          </button>
        )}
      </form>
      {thongBao?.loi && <p className="thong-bao-loi">{thongBao.loi}</p>}
      {thongBao?.ok && <p className="thong-bao-ok">{thongBao.ok}</p>}

      <table style={{ marginTop: 14 }}>
        <thead>
          <tr>
            <th>Tên đăng nhập</th>
            <th>Họ tên</th>
            <th>Vai trò</th>
            <th>Trạng thái</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {ds.map((nv) => (
            <tr key={nv.maNV}>
              <td>
                {nv.tenDangNhap}
                {laChinhMinh(nv) && <span className="mo-ta"> (bạn)</span>}
              </td>
              <td>{nv.hoTen}</td>
              <td>{VAI_TRO[nv.vaiTro]}</td>
              <td>
                <span className={nv.hoatDong ? 'nhan nhan-xanh' : 'nhan nhan-do'}>
                  {nv.hoatDong ? 'Hoạt động' : 'Đã khóa'}
                </span>
              </td>
              <td className="so">
                <button className="nut nut-phu nut-nho" onClick={() => batDauSua(nv)}>
                  Sửa
                </button>{' '}
                <button className="nut nut-phu nut-nho" onClick={() => datLaiMatKhau(nv)}>
                  Đặt lại MK
                </button>{' '}
                {!laChinhMinh(nv) && (
                  <button className={nv.hoatDong ? 'nut nut-do nut-nho' : 'nut nut-phu nut-nho'} onClick={() => doiKhoa(nv)}>
                    {nv.hoatDong ? 'Khóa' : 'Mở khóa'}
                  </button>
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
