import { useState } from 'react'
import { goiApi, luuToken } from '../api'

export default function DangNhap({ onDangNhap }) {
  const [tenDangNhap, setTenDangNhap] = useState('')
  const [matKhau, setMatKhau] = useState('')
  const [loi, setLoi] = useState('')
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
    } finally {
      setDangGui(false)
    }
  }

  return (
    <div className="trang-dang-nhap">
      <form className="the the-dang-nhap" onSubmit={guiForm}>
        <h1>Quản lý nhà hàng</h1>
        <p className="mo-ta">Nhóm 10 – Đăng nhập để bắt đầu ca làm việc</p>
        <label>
          Tên đăng nhập
          <input value={tenDangNhap} onChange={(e) => setTenDangNhap(e.target.value)} autoFocus />
        </label>
        <label>
          Mật khẩu
          <input type="password" value={matKhau} onChange={(e) => setMatKhau(e.target.value)} />
        </label>
        {loi && <p className="thong-bao-loi">{loi}</p>}
        <button className="nut nut-chinh" disabled={dangGui}>
          {dangGui ? 'Đang đăng nhập...' : 'Đăng nhập'}
        </button>
      </form>
    </div>
  )
}
