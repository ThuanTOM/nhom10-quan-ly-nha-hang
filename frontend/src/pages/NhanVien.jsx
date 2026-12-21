import { useCallback, useEffect, useState } from 'react'
import { ExclamationCircleFilled, ReloadOutlined, TeamOutlined } from '@ant-design/icons'
import { goiApi } from '../api'
import CompleteButton from '../components/microkit/CompleteButton.jsx'
import { SkeletonBlock } from '../components/microkit/SkeletonReveal.jsx'
import { useToast } from '../components/microkit/toastContext.js'

const VAI_TRO = { QUAN_LY: 'Quản lý', THU_NGAN: 'Thu ngân', PHUC_VU: 'Phục vụ', BEP: 'Bếp' }
const FORM_TRONG = { tenDangNhap: '', matKhau: '', hoTen: '', vaiTro: 'PHUC_VU', hoatDong: true }

// KAN-19: Quan ly nhan vien va tai khoan (chi Quan ly).
export default function NhanVien({ nguoiDung }) {
  const toast = useToast()
  const [ds, setDs] = useState([])
  const [form, setForm] = useState(FORM_TRONG)
  const [dangSua, setDangSua] = useState(null)
  const [dangTai, setDangTai] = useState(true)
  const [loiTai, setLoiTai] = useState('')
  const [dangLuu, setDangLuu] = useState(false)
  const [dangXuLy, setDangXuLy] = useState('')

  const taiLai = useCallback(async () => {
    const duLieu = await goiApi('/nhan-vien')
    setDs(duLieu)
    setLoiTai('')
  }, [])

  useEffect(() => {
    let huy = false
    taiLai()
      .catch((e) => {
        if (!huy) setLoiTai(e.message)
      })
      .finally(() => {
        if (!huy) setDangTai(false)
      })
    return () => {
      huy = true
    }
  }, [taiLai])

  async function thuLai() {
    setDangTai(true)
    try {
      await taiLai()
    } catch (e) {
      setLoiTai(e.message)
    } finally {
      setDangTai(false)
    }
  }

  async function chay(hanhDong, thanhCong) {
    try {
      await hanhDong()
      await taiLai()
      toast.thanhCong(thanhCong)
      return true
    } catch (e) {
      toast.baoLoi(e.message)
      return false
    }
  }

  async function luu(e) {
    e.preventDefault()
    setDangLuu(true)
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
    setDangLuu(false)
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

  async function doiKhoa(nv) {
    const hanhDong = nv.hoatDong ? 'Khóa' : 'Mở khóa'
    if (!window.confirm(`${hanhDong} tài khoản ${nv.tenDangNhap}?`)) return
    setDangXuLy(`khoa-${nv.maNV}`)
    await chay(
      () =>
        goiApi(`/nhan-vien/${nv.maNV}`, {
          method: 'PUT',
          body: { hoTen: nv.hoTen, vaiTro: nv.vaiTro, hoatDong: !nv.hoatDong },
        }),
      `Đã ${hanhDong.toLowerCase()} ${nv.tenDangNhap}`,
    )
    setDangXuLy('')
  }

  async function datLaiMatKhau(nv) {
    const mk = window.prompt(`Mật khẩu mới cho ${nv.tenDangNhap} (tối thiểu 6 ký tự):`)
    if (mk === null) return
    setDangXuLy(`mk-${nv.maNV}`)
    await chay(
      () => goiApi(`/nhan-vien/${nv.maNV}/mat-khau`, { method: 'PUT', body: { matKhauMoi: mk } }),
      `Đã đặt lại mật khẩu cho ${nv.tenDangNhap}`,
    )
    setDangXuLy('')
  }

  const laChinhMinh = (nv) => nv.tenDangNhap === nguoiDung?.tenDangNhap

  if (dangTai) {
    return (
      <div className="the sk-the" aria-hidden="true">
        <SkeletonBlock width="35%" height={24} />
        <SkeletonBlock width="100%" height={44} />
        {[0, 1, 2, 3].map((i) => (
          <SkeletonBlock key={i} width="100%" height={40} />
        ))}
      </div>
    )
  }

  if (loiTai && ds.length === 0) {
    return (
      <div className="the the--dinh trang-thai-loi" role="alert">
        <ExclamationCircleFilled aria-hidden="true" style={{ fontSize: 28, color: 'var(--q-red)' }} />
        <h2>Không tải được danh sách nhân viên</h2>
        <p className="thong-bao-loi">{loiTai}</p>
        <button type="button" className="nut nut-phu" onClick={thuLai}>
          <ReloadOutlined aria-hidden="true" /> Thử lại
        </button>
      </div>
    )
  }

  return (
    <div className="thuc-don">
      <section className="the" aria-labelledby="nv-form-tieu-de">
        <div className="the-dau">
          <div>
            <h2 id="nv-form-tieu-de">{dangSua ? 'Sửa nhân viên' : 'Tạo tài khoản'}</h2>
            <p className="mo-ta">
              {dangSua ? `Đang sửa ${dangSua.tenDangNhap}` : 'Thêm tài khoản nhân viên mới'}
            </p>
          </div>
          <span className="chi-so__icon" aria-hidden="true"><TeamOutlined /></span>
        </div>

        <form className="hang-cong-cu" onSubmit={luu}>
          {dangSua ? (
            <label htmlFor="nv-tendn">
              Tên đăng nhập
              <input id="nv-tendn" value={dangSua.tenDangNhap} disabled />
            </label>
          ) : (
            <>
              <label htmlFor="nv-tendn">
                Tên đăng nhập
                <input
                  id="nv-tendn"
                  value={form.tenDangNhap}
                  maxLength={50}
                  autoComplete="off"
                  onChange={(e) => setForm({ ...form, tenDangNhap: e.target.value })}
                  required
                />
              </label>
              <label htmlFor="nv-matkhau">
                Mật khẩu
                <input
                  id="nv-matkhau"
                  type="password"
                  autoComplete="new-password"
                  minLength={6}
                  value={form.matKhau}
                  onChange={(e) => setForm({ ...form, matKhau: e.target.value })}
                  required
                />
              </label>
            </>
          )}
          <label htmlFor="nv-hoten">
            Họ tên
            <input
              id="nv-hoten"
              value={form.hoTen}
              maxLength={100}
              onChange={(e) => setForm({ ...form, hoTen: e.target.value })}
              required
            />
          </label>
          <label htmlFor="nv-vaitro">
            Vai trò
            <select
              id="nv-vaitro"
              value={form.vaiTro}
              disabled={Boolean(dangSua && laChinhMinh(dangSua))}
              onChange={(e) => setForm({ ...form, vaiTro: e.target.value })}
            >
              {Object.entries(VAI_TRO).map(([k, v]) => (
                <option key={k} value={k}>
                  {v}
                </option>
              ))}
            </select>
          </label>
          <CompleteButton
            type="submit"
            variant="chinh"
            loading={dangLuu}
            loadingText={dangSua ? 'Đang lưu...' : 'Đang tạo...'}
          >
            {dangSua ? 'Lưu' : 'Tạo tài khoản'}
          </CompleteButton>
          {dangSua && (
            <button type="button" className="nut nut-phu" onClick={huySua} disabled={dangLuu}>
              Hủy
            </button>
          )}
        </form>
      </section>

      <section className="the" aria-labelledby="nv-ds-tieu-de">
        <div className="the-dau">
          <div>
            <h2 id="nv-ds-tieu-de">Danh sách nhân viên</h2>
            <p className="mo-ta">{ds.length} tài khoản</p>
          </div>
        </div>

        {ds.length === 0 ? (
          <div className="trang-rong">
            <TeamOutlined aria-hidden="true" />
            <strong>Chưa có nhân viên nào</strong>
            <span>Tạo tài khoản đầu tiên bằng biểu mẫu phía trên.</span>
          </div>
        ) : (
          <div className="bang-cuon">
            <table>
              <thead>
                <tr>
                  <th>Tên đăng nhập</th>
                  <th>Họ tên</th>
                  <th>Vai trò</th>
                  <th>Trạng thái</th>
                  <th><span className="an-doc">Thao tác</span></th>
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
                      <span className="nhom-nut">
                        <button
                          type="button"
                          className="nut nut-phu nut-nho"
                          onClick={() => batDauSua(nv)}
                          aria-label={`Sửa ${nv.tenDangNhap}`}
                        >
                          Sửa
                        </button>
                        <button
                          type="button"
                          className="nut nut-phu nut-nho"
                          onClick={() => datLaiMatKhau(nv)}
                          disabled={dangXuLy === `mk-${nv.maNV}`}
                          aria-label={`Đặt lại mật khẩu cho ${nv.tenDangNhap}`}
                        >
                          {dangXuLy === `mk-${nv.maNV}` ? 'Đang đặt lại...' : 'Đặt lại MK'}
                        </button>
                        {!laChinhMinh(nv) && (
                          <button
                            type="button"
                            className={nv.hoatDong ? 'nut nut-do nut-nho' : 'nut nut-phu nut-nho'}
                            onClick={() => doiKhoa(nv)}
                            disabled={dangXuLy === `khoa-${nv.maNV}`}
                            aria-label={`${nv.hoatDong ? 'Khóa' : 'Mở khóa'} tài khoản ${nv.tenDangNhap}`}
                          >
                            {dangXuLy === `khoa-${nv.maNV}` ? 'Đang lưu...' : nv.hoatDong ? 'Khóa' : 'Mở khóa'}
                          </button>
                        )}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </section>
    </div>
  )
}
