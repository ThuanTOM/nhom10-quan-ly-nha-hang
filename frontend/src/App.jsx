import { useCallback, useEffect, useRef, useState } from 'react'
import { MenuFoldOutlined, MenuUnfoldOutlined } from '@ant-design/icons'
import AppBar from '@mui/material/AppBar'
import Box from '@mui/material/Box'
import Breadcrumbs from '@mui/material/Breadcrumbs'
import Drawer from '@mui/material/Drawer'
import Toolbar from '@mui/material/Toolbar'
import Tooltip from '@mui/material/Tooltip'
import useMediaQuery from '@mui/material/useMediaQuery'
import './App.css'
import { dinhDangTien, goiApi, layToken, luuToken } from './api'
import Chatbot from './components/Chatbot'
import {
  KitchenIcon, LogOutIcon, MenuIcon, NotificationsIcon, OverviewIcon, RefreshIcon,
  ReportsIcon, RestaurantLogoIcon, StaffIcon, TableLayoutIcon, TableManagementIcon,
} from './components/icons/RestaurantIcons.jsx'
import { PhHouseIcon, TongQuanBowlIcon } from './components/icons/DashboardIcons.jsx'
import SpotlightMenu from './components/microkit/SpotlightMenu.jsx'
import BaoCao from './pages/BaoCao'
import DangNhap from './pages/DangNhap'
import KetQuaVnPay from './pages/KetQuaVnPay'
import ManHinhBep from './pages/ManHinhBep'
import NhanVien from './pages/NhanVien'
import QuanLyBan from './pages/QuanLyBan'
import SoDoBan from './pages/SoDoBan'
import ThucDon from './pages/ThucDon'
import TongQuan from './pages/TongQuan'

const TEN_VAI_TRO = {
  QUAN_LY: 'Quản lý',
  THU_NGAN: 'Thu ngân',
  PHUC_VU: 'Phục vụ',
  BEP: 'Bếp',
}

// Menu hien theo vai tro (KAN-11: phuc vu khong thay menu Bao cao).
const MENU = [
  { key: 'dashboard', ten: 'Tổng quan', nhom: 'TỔNG QUAN', icon: OverviewIcon, vaiTro: ['QUAN_LY'] },
  { key: 'so-do-ban', ten: 'Sơ đồ bàn', nhom: 'NGHIỆP VỤ', icon: TableLayoutIcon, vaiTro: ['QUAN_LY', 'PHUC_VU', 'THU_NGAN'] },
  { key: 'bep', ten: 'Bếp', nhom: 'NGHIỆP VỤ', icon: KitchenIcon, vaiTro: ['QUAN_LY', 'BEP'] },
  { key: 'bao-cao', ten: 'Báo cáo', nhom: 'NGHIỆP VỤ', icon: ReportsIcon, vaiTro: ['QUAN_LY'] },
  { key: 'quan-ly-ban', ten: 'Quản lý bàn', nhom: 'QUẢN TRỊ', icon: TableManagementIcon, vaiTro: ['QUAN_LY'] },
  { key: 'thuc-don', ten: 'Thực đơn', nhom: 'QUẢN TRỊ', icon: MenuIcon, vaiTro: ['QUAN_LY'] },
  { key: 'nhan-vien', ten: 'Nhân viên', nhom: 'QUẢN TRỊ', icon: StaffIcon, vaiTro: ['QUAN_LY'] },
]

const RONG_MENU = 215

const TRANG = {
  dashboard: TongQuan,
  'so-do-ban': SoDoBan,
  bep: ManHinhBep,
  'quan-ly-ban': QuanLyBan,
  'thuc-don': ThucDon,
  'nhan-vien': NhanVien,
  'bao-cao': BaoCao,
}

const THONG_BAO_TRONG = { items: [], loi: '', dangTai: false }

function Logo() {
  return (
    <div className="thuong-hieu">
      <span className="thuong-hieu__an" aria-hidden="true">
        <img src="/chef_logo.svg" alt="" className="thuong-hieu__logo" draggable="false" />
      </span>
      <span className="thuong-hieu__chu">
        <span className="thuong-hieu__ten">Nhà hàng</span>
        <span className="thuong-hieu__phu">Nhóm 10</span>
      </span>
    </div>
  )
}

export default function App() {
  const [nguoiDung, setNguoiDung] = useState(null)
  const [dangKiemTra, setDangKiemTra] = useState(Boolean(layToken()))
  const [trang, setTrang] = useState(null)
  const manHinhRong = useMediaQuery((t) => t.breakpoints.up('lg'))
  const [moMenu, setMoMenu] = useState(true)
  useEffect(() => setMoMenu(manHinhRong), [manHinhRong])
  // KAN-22: VNPay chuyen ve /vnpay-ket-qua?vnp_...
  const [ketQuaVnPay, setKetQuaVnPay] = useState(window.location.pathname === '/vnpay-ket-qua')

  const [moThongBao, setMoThongBao] = useState(false)
  const [thongBao, setThongBao] = useState(THONG_BAO_TRONG)
  const hopThongBaoRef = useRef(null)

  // Mo lai trang: dung token cu de lay thong tin nguoi dung.
  useEffect(() => {
    if (!layToken()) return
    goiApi('/auth/me')
      .then(setNguoiDung)
      .catch(() => luuToken(null))
      .finally(() => setDangKiemTra(false))
  }, [])

  const nguonThongBao = nguoiDung?.vaiTro === 'QUAN_LY' || nguoiDung?.vaiTro === 'BEP' ? 'bep' : 'ban'

  const taiThongBao = useCallback(async () => {
    setThongBao((tb) => ({ ...tb, dangTai: true, loi: '' }))
    try {
      if (nguonThongBao === 'bep') {
        const ds = await goiApi('/bep/mon-cho')
        setThongBao({
          dangTai: false,
          loi: '',
          items: ds.map((m) => ({
            id: m.id,
            tieuDe: `${m.soLuong} × ${m.tenMon}`,
            phu: `${m.tenBan} · gọi lúc ${new Date(m.thoiGianGoi).toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })}`,
            nhan: m.trangThaiBep === 'CHO_LAM' ? 'Chờ làm' : 'Đang làm',
            nhanLop: m.trangThaiBep === 'CHO_LAM' ? 'nhan-vang' : 'nhan-trung',
          })),
        })
      } else {
        const ds = await goiApi('/so-do-ban')
        setThongBao({
          dangTai: false,
          loi: '',
          items: ds
            .filter((b) => b.maHD)
            .map((b) => ({
              id: b.maBan,
              tieuDe: b.tenBan,
              phu: `${b.tenKV} · ${b.soGhe} ghế · ${dinhDangTien(b.tamTinh)}`,
              nhan: b.soMonChuaXong > 0 ? `${b.soMonChuaXong} món chờ` : 'Đang mở',
              nhanLop: b.soMonChuaXong > 0 ? 'nhan-vang' : 'nhan-xanh',
            })),
        })
      }
    } catch (e) {
      setThongBao((tb) => ({ ...tb, dangTai: false, loi: e.message }))
    }
  }, [nguonThongBao])

  useEffect(() => {
    if (!nguoiDung) return undefined
    taiThongBao()
    const t = setInterval(() => {
      if (!document.hidden) taiThongBao()
    }, 15000)
    return () => clearInterval(t)
  }, [nguoiDung, taiThongBao])

  useEffect(() => {
    if (!moThongBao) return undefined
    const xuLyNgoai = (e) => {
      if (hopThongBaoRef.current && !hopThongBaoRef.current.contains(e.target)) setMoThongBao(false)
    }
    const xuLyPhim = (e) => {
      if (e.key === 'Escape') setMoThongBao(false)
    }
    document.addEventListener('pointerdown', xuLyNgoai)
    document.addEventListener('keydown', xuLyPhim)
    return () => {
      document.removeEventListener('pointerdown', xuLyNgoai)
      document.removeEventListener('keydown', xuLyPhim)
    }
  }, [moThongBao])

  const menu = nguoiDung ? MENU.filter((m) => m.vaiTro.includes(nguoiDung.vaiTro)) : []
  const trangHienTai = menu.find((m) => m.key === trang) || menu[0]

  function chonTrang(key) {
    setTrang(key)
    setMoThongBao(false)
    if (ketQuaVnPay) {
      window.history.replaceState(null, '', '/')
      setKetQuaVnPay(false)
    }
    if (!manHinhRong) setMoMenu(false)
  }

  async function dangXuat() {
    try {
      await goiApi('/auth/logout', { method: 'POST' })
    } catch {
      /* van dang xuat phia client */
    }
    luuToken(null)
    setNguoiDung(null)
    setTrang(null)
    setMoThongBao(false)
    setThongBao(THONG_BAO_TRONG)
  }

  if (dangKiemTra) return <div className="trang-tai">Đang tải...</div>
  if (!nguoiDung) return <DangNhap onDangNhap={setNguoiDung} />

  const Trang = TRANG[trangHienTai?.key]
  const noiDungMenu = (
    <div className="thanh-ben__trong">
      <Logo />
      <div className="thanh-ben__vach" />
      <SpotlightMenu menu={menu} activeKey={trangHienTai?.key} onSelect={chonTrang} />
      <div className="thanh-ben__chan">
        <RestaurantLogoIcon size={16} strokeWidth={2.2} aria-hidden="true" />
        <span>Nhóm 10 · Quản lý nhà hàng</span>
      </div>
    </div>
  )
  const tieuDe = ketQuaVnPay ? 'Kết quả VNPay' : trangHienTai?.ten
  const chuDau = nguoiDung.hoTen?.trim().split(/\s+/).pop()?.[0]?.toUpperCase() || '?'
  const nhanChuong = nguonThongBao === 'bep' ? 'Món trong bếp' : 'Bàn đang mở'
  const tieuDeThongBao = nguonThongBao === 'bep' ? 'Bếp đang xử lý' : 'Bàn đang mở'

  return (
    <Box className="khung-app">
      <a className="bo-qua" href="#noi-dung-chinh">Bỏ qua điều hướng</a>
      <AppBar
        position="fixed"
        className="thanh-tren"
        sx={{
          width: manHinhRong && moMenu ? `calc(100% - ${RONG_MENU}px)` : '100%',
          ml: manHinhRong && moMenu ? `${RONG_MENU}px` : 0,
        }}
      >
        <Toolbar>
          <button
            type="button"
            className="nut-icon"
            onClick={() => setMoMenu(!moMenu)}
            aria-label={moMenu ? 'Thu gọn menu' : 'Mở menu'}
            aria-expanded={moMenu}
          >
            {moMenu && manHinhRong ? <MenuFoldOutlined /> : <MenuUnfoldOutlined />}
          </button>
          <span className="thanh-tren__ten">Nhà hàng Nhóm 10</span>
          <div className="thanh-tren__phai">
            <div className="thong-bao" ref={hopThongBaoRef}>
              <button
                type="button"
                className="nut-thong-bao"
                aria-label={
                  thongBao.items.length > 0
                    ? `${nhanChuong}, ${thongBao.items.length} mục mới`
                    : `${nhanChuong}, không có mục mới`
                }
                aria-expanded={moThongBao}
                onClick={() => {
                  const mo = !moThongBao
                  setMoThongBao(mo)
                  if (mo) taiThongBao()
                }}
              >
                <NotificationsIcon
                  size={38}
                  strokeWidth={2.2}
                  badgeCount={thongBao.items.length > 0 ? thongBao.items.length : null}
                />
              </button>
              {moThongBao && (
                <div className="thong-bao__bang" role="dialog" aria-label={tieuDeThongBao}>
                  <div className="thong-bao__dau">
                    <h3>{tieuDeThongBao}</h3>
                    <span className="nhan nhan-trung">{thongBao.items.length}</span>
                  </div>
                  {thongBao.loi ? (
                    <div className="thong-bao__loi">
                      <p className="thong-bao-loi" role="alert">{thongBao.loi}</p>
                      <button type="button" className="nut nut-phu nut-nho" onClick={taiThongBao}>
                        <RefreshIcon size={16} /> Thử lại
                      </button>
                    </div>
                  ) : thongBao.items.length === 0 ? (
                    <div className="trang-rong trang-rong--nho">
                      {thongBao.dangTai
                        ? 'Đang tải...'
                        : nguonThongBao === 'bep'
                          ? 'Không có món nào đang chờ hoặc đang làm.'
                          : 'Không có bàn nào đang mở.'}
                    </div>
                  ) : (
                    <div className="thong-bao__ds">
                      {thongBao.items.map((item) => (
                        <div key={item.id} className="thong-bao__dong">
                          <span className={`nhan ${item.nhanLop}`}>{item.nhan}</span>
                          <div>
                            <strong>{item.tieuDe}</strong>
                            <small>{item.phu}</small>
                          </div>
                        </div>
                      ))}
                    </div>
                  )}
                  <div className="thong-bao__chan">
                    <button
                      type="button"
                      className="nut nut-phu nut-nho"
                      onClick={() => chonTrang(nguonThongBao === 'bep' ? 'bep' : 'so-do-ban')}
                    >
                      {nguonThongBao === 'bep' ? 'Mở màn hình bếp' : 'Mở sơ đồ bàn'}
                    </button>
                  </div>
                </div>
              )}
            </div>

            <div className="nguoi-dung">
              <span className="nguoi-dung__anh" aria-hidden="true">{chuDau}</span>
              <span className="nguoi-dung__chu">
                <span className="nguoi-dung__ten">{nguoiDung.hoTen}</span>
                <span className="nguoi-dung__vai">{TEN_VAI_TRO[nguoiDung.vaiTro]}</span>
              </span>
            </div>
            <Tooltip title="Đăng xuất">
              <button type="button" className="nut-dang-xuat" onClick={dangXuat} aria-label="Đăng xuất">
                <LogOutIcon size={18} strokeWidth={2.2} />
                <span className="nut-dang-xuat__chu">Đăng xuất</span>
              </button>
            </Tooltip>
          </div>
        </Toolbar>
      </AppBar>

      {manHinhRong ? (
        <Drawer
          variant="persistent"
          open={moMenu}
          className="thanh-ben"
          sx={{ width: moMenu ? RONG_MENU : 0, flexShrink: 0 }}
        >
          {noiDungMenu}
        </Drawer>
      ) : (
        <Drawer
          variant="temporary"
          open={moMenu}
          onClose={() => setMoMenu(false)}
          className="thanh-ben"
        >
          {noiDungMenu}
        </Drawer>
      )}

      <main id="noi-dung-chinh" className="noi-dung-chinh" tabIndex={-1}>
        <Toolbar />
        <div className="dau-trang">
          <Breadcrumbs className="duong-dan" aria-label="Đường dẫn">
            <span className="duong-dan__nha">
              <PhHouseIcon size={14} />
              <span>Trang chủ</span>
            </span>
            <span>{tieuDe}</span>
          </Breadcrumbs>
          <h1>
            {trangHienTai?.key === 'dashboard' && !ketQuaVnPay && (
              <TongQuanBowlIcon size={28} className="dau-trang__icon" />
            )}
            <span>{tieuDe}</span>
          </h1>
        </div>
        <div className="noi-dung">
          {ketQuaVnPay ? (
            <KetQuaVnPay
              onXong={() => {
                window.history.replaceState(null, '', '/')
                setKetQuaVnPay(false)
              }}
            />
          ) : Trang ? (
            <Trang nguoiDung={nguoiDung} onDieuHuong={chonTrang} />
          ) : (
            <div className="the">Chức năng “{trangHienTai?.ten}” đang được phát triển.</div>
          )}
        </div>
      </main>
      <Chatbot key={nguoiDung.tenDangNhap} nguoiDung={nguoiDung} />
    </Box>
  )
}
