import { useEffect, useState } from 'react'
import './App.css'
import { goiApi, layToken, luuToken } from './api'
import Chatbot from './components/Chatbot'
import BaoCao from './pages/BaoCao'
import DangNhap from './pages/DangNhap'
import ManHinhBep from './pages/ManHinhBep'
import NhanVien from './pages/NhanVien'
import QuanLyBan from './pages/QuanLyBan'
import SoDoBan from './pages/SoDoBan'
import ThucDon from './pages/ThucDon'
import KetQuaVnPay from './pages/KetQuaVnPay'

const TEN_VAI_TRO = {
  QUAN_LY: 'Quản lý',
  THU_NGAN: 'Thu ngân',
  PHUC_VU: 'Phục vụ',
  BEP: 'Bếp',
}

// Menu hien theo vai tro (KAN-11: phuc vu khong thay menu Bao cao).
const MENU = [
  { key: 'so-do-ban', ten: 'Sơ đồ bàn', vaiTro: ['QUAN_LY', 'PHUC_VU', 'THU_NGAN'] },
  { key: 'bep', ten: 'Bếp', vaiTro: ['QUAN_LY', 'BEP'] },
  { key: 'quan-ly-ban', ten: 'Quản lý bàn', vaiTro: ['QUAN_LY'] },
  { key: 'thuc-don', ten: 'Thực đơn', vaiTro: ['QUAN_LY'] },
  { key: 'nhan-vien', ten: 'Nhân viên', vaiTro: ['QUAN_LY'] },
  { key: 'bao-cao', ten: 'Báo cáo', vaiTro: ['QUAN_LY'] },
]

const TRANG = {
  'so-do-ban': SoDoBan,
  bep: ManHinhBep,
  'quan-ly-ban': QuanLyBan,
  'thuc-don': ThucDon,
  'nhan-vien': NhanVien,
  'bao-cao': BaoCao,
}

function ChuaCo({ ten }) {
  return <div className="the">Chức năng “{ten}” đang được phát triển.</div>
}

export default function App() {
  const [nguoiDung, setNguoiDung] = useState(null)
  const [dangKiemTra, setDangKiemTra] = useState(Boolean(layToken()))
  const [trang, setTrang] = useState(null)
  // KAN-22: VNPay chuyen ve /vnpay-ket-qua?vnp_...
  const [ketQuaVnPay, setKetQuaVnPay] = useState(window.location.pathname === '/vnpay-ket-qua')

  // Mo lai trang: dung token cu de lay thong tin nguoi dung.
  useEffect(() => {
    if (!layToken()) return
    goiApi('/auth/me')
      .then(setNguoiDung)
      .catch(() => luuToken(null))
      .finally(() => setDangKiemTra(false))
  }, [])

  const menu = nguoiDung ? MENU.filter((m) => m.vaiTro.includes(nguoiDung.vaiTro)) : []
  const trangHienTai = menu.find((m) => m.key === trang) || menu[0]

  async function dangXuat() {
    try {
      await goiApi('/auth/logout', { method: 'POST' })
    } catch {
      /* van dang xuat phia client */
    }
    luuToken(null)
    setNguoiDung(null)
    setTrang(null)
  }

  if (dangKiemTra) return <div className="dang-tai">Đang tải...</div>
  if (!nguoiDung) return <DangNhap onDangNhap={setNguoiDung} />

  const Trang = TRANG[trangHienTai?.key]
  return (
    <div className="khung">
      <header className="thanh-tren">
        <strong>🍜 Nhà hàng Nhóm 10</strong>
        <nav>
          {menu.map((m) => (
            <button
              key={m.key}
              className={m.key === trangHienTai?.key ? 'menu dang-chon' : 'menu'}
              onClick={() => setTrang(m.key)}
            >
              {m.ten}
            </button>
          ))}
        </nav>
        <div className="nguoi-dung">
          <span>
            {nguoiDung.hoTen} · <em>{TEN_VAI_TRO[nguoiDung.vaiTro]}</em>
          </span>
          <button className="nut nut-phu" onClick={dangXuat}>
            Đăng xuất
          </button>
        </div>
      </header>
      <main className="noi-dung">
        {ketQuaVnPay ? (
          <KetQuaVnPay
            onXong={() => {
              window.history.replaceState(null, '', '/')
              setKetQuaVnPay(false)
            }}
          />
        ) : Trang ? (
          <Trang nguoiDung={nguoiDung} />
        ) : (
          <ChuaCo ten={trangHienTai?.ten} />
        )}
      </main>
      <Chatbot key={nguoiDung.tenDangNhap} nguoiDung={nguoiDung} />
    </div>
  )
}
