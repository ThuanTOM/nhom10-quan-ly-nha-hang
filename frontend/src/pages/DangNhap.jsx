import { useState } from 'react'
import {
  CheckCircleFilled, ExclamationCircleFilled, EyeInvisibleOutlined, EyeOutlined,
} from '@ant-design/icons'
import { goiApi, luuToken } from '../api'
import CompleteButton from '../components/microkit/CompleteButton.jsx'
import ShakeField from '../components/microkit/ShakeField.jsx'

const DIEM_MANH = [
  'Sơ đồ bàn, gọi món và thanh toán tại quầy',
  'Màn hình bếp cập nhật theo thời gian thực',
  'Báo cáo doanh thu, thực đơn và nhân viên',
  'Trợ lý hỗ trợ theo từng vai trò',
]

export default function DangNhap({ onDangNhap }) {
  const [tenDangNhap, setTenDangNhap] = useState('')
  const [matKhau, setMatKhau] = useState('')
  const [hienMatKhau, setHienMatKhau] = useState(false)
  const [loi, setLoi] = useState('')
  const [lanThu, setLanThu] = useState(0)
  const [dangGui, setDangGui] = useState(false)

  async function guiForm(e) {
    e.preventDefault()
    setLoi('')
    setDangGui(true)
    try {
      const nd = await goiApi('/auth/login', { method: 'POST', body: { tenDangNhap, matKhau } })
      luuToken(nd.token)
      onDangNhap(nd)
    } catch (err) {
      setLoi(err.message)
      setLanThu((n) => n + 1)
    } finally {
      setDangGui(false)
    }
  }

  return (
    <div className="trang-dang-nhap">
      <section className="dang-nhap-trai" aria-label="Giới thiệu hệ thống">
        <div className="dang-nhap-trai__noi">
          <span className="dang-nhap-trai__huy">
            <img src="/chef_logo.svg" alt="" className="dang-nhap-trai__logo" draggable="false" />
            <span>Nhóm 10 · Quản lý nhà hàng</span>
          </span>
          <h1>
            Điều hành nhà hàng, <em>trọn một mạch.</em>
          </h1>
          <p className="mo-ta">
            Từ sơ đồ bàn, gọi món, màn hình bếp đến thanh toán và báo cáo doanh thu — mọi nghiệp vụ trong một
            không gian làm việc duy nhất.
          </p>
          <ul className="dang-nhap-trai__ds">
            {DIEM_MANH.map((d) => (
              <li key={d}>
                <CheckCircleFilled aria-hidden="true" />
                <span>{d}</span>
              </li>
            ))}
          </ul>
        </div>
      </section>

      <main className="dang-nhap-phai">
        <div className="the the--noi the--dinh dang-nhap-the">
          <div className="dang-nhap-the__dau">
            <h2>Đăng nhập</h2>
            <p className="mo-ta">Đăng nhập để bắt đầu ca làm việc.</p>
          </div>

          <form onSubmit={guiForm}>
            <ShakeField error={Boolean(loi)} attempt={lanThu}>
              <div className="o-nhap">
                <label htmlFor="ten-dang-nhap">Tên đăng nhập</label>
                <div className={`o-nhap__hop${loi ? ' o-nhap--loi' : ''}`}>
                  <input
                    id="ten-dang-nhap"
                    name="tenDangNhap"
                    value={tenDangNhap}
                    onChange={(e) => {
                      setTenDangNhap(e.target.value)
                      if (loi) setLoi('')
                    }}
                    placeholder="Nhập tên đăng nhập"
                    autoComplete="username"
                    autoFocus
                    required
                    aria-invalid={Boolean(loi) || undefined}
                    aria-describedby={loi ? 'loi-dang-nhap' : undefined}
                  />
                </div>
              </div>

              <div className="o-nhap">
                <label htmlFor="mat-khau">Mật khẩu</label>
                <div className={`o-nhap__hop o-nhap__hop--mat-khau${loi ? ' o-nhap--loi' : ''}`}>
                  <input
                    id="mat-khau"
                    name="matKhau"
                    type={hienMatKhau ? 'text' : 'password'}
                    value={matKhau}
                    onChange={(e) => {
                      setMatKhau(e.target.value)
                      if (loi) setLoi('')
                    }}
                    placeholder="Nhập mật khẩu"
                    autoComplete="current-password"
                    required
                    aria-invalid={Boolean(loi) || undefined}
                    aria-describedby={loi ? 'loi-dang-nhap' : undefined}
                  />
                  <button
                    type="button"
                    className="nut-mat-khau"
                    aria-label={hienMatKhau ? 'Ẩn mật khẩu' : 'Hiện mật khẩu'}
                    aria-pressed={hienMatKhau}
                    onClick={() => setHienMatKhau(!hienMatKhau)}
                  >
                    {hienMatKhau ? <EyeOutlined aria-hidden="true" /> : <EyeInvisibleOutlined aria-hidden="true" />}
                  </button>
                </div>
              </div>

              {loi && (
                <p id="loi-dang-nhap" className="thong-bao-loi" role="alert">
                  <ExclamationCircleFilled aria-hidden="true" />
                  <span>{loi}</span>
                </p>
              )}

              <CompleteButton
                type="submit"
                variant="chinh"
                loading={dangGui}
                loadingText="Đang đăng nhập..."
                className="nut-rong nut-lon"
              >
                Đăng nhập
              </CompleteButton>
            </ShakeField>
          </form>
        </div>
        <p className="dang-nhap-chan">Đồ án Công nghệ phần mềm · Nhóm 10</p>
      </main>
    </div>
  )
}
