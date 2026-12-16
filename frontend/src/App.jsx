import { useEffect, useState } from 'react'
import {
  AppstoreOutlined, BarChartOutlined, FireOutlined, LogoutOutlined, MenuFoldOutlined,
  MenuUnfoldOutlined, ReadOutlined, TableOutlined, TeamOutlined,
} from '@ant-design/icons'
import AppBar from '@mui/material/AppBar'
import Avatar from '@mui/material/Avatar'
import Box from '@mui/material/Box'
import Breadcrumbs from '@mui/material/Breadcrumbs'
import Drawer from '@mui/material/Drawer'
import IconButton from '@mui/material/IconButton'
import List from '@mui/material/List'
import ListItemButton from '@mui/material/ListItemButton'
import ListItemIcon from '@mui/material/ListItemIcon'
import ListItemText from '@mui/material/ListItemText'
import Stack from '@mui/material/Stack'
import Toolbar from '@mui/material/Toolbar'
import Tooltip from '@mui/material/Tooltip'
import Typography from '@mui/material/Typography'
import useMediaQuery from '@mui/material/useMediaQuery'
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

// Menu hien theo vai tro (KAN-11: phuc vu khong thay menu Bao cao). KAN-26: chia nhom + icon kieu Mantis.
const MENU = [
  { key: 'so-do-ban', ten: 'Sơ đồ bàn', nhom: 'Nghiệp vụ', icon: AppstoreOutlined, vaiTro: ['QUAN_LY', 'PHUC_VU', 'THU_NGAN'] },
  { key: 'bep', ten: 'Bếp', nhom: 'Nghiệp vụ', icon: FireOutlined, vaiTro: ['QUAN_LY', 'BEP'] },
  { key: 'bao-cao', ten: 'Báo cáo', nhom: 'Nghiệp vụ', icon: BarChartOutlined, vaiTro: ['QUAN_LY'] },
  { key: 'quan-ly-ban', ten: 'Quản lý bàn', nhom: 'Quản trị', icon: TableOutlined, vaiTro: ['QUAN_LY'] },
  { key: 'thuc-don', ten: 'Thực đơn', nhom: 'Quản trị', icon: ReadOutlined, vaiTro: ['QUAN_LY'] },
  { key: 'nhan-vien', ten: 'Nhân viên', nhom: 'Quản trị', icon: TeamOutlined, vaiTro: ['QUAN_LY'] },
]

const RONG_MENU = 260

function Logo() {
  return (
    <Stack direction="row" spacing={1.25} sx={{ alignItems: 'center' }}>
      <Box
        sx={{
          width: 34, height: 34, borderRadius: 1, bgcolor: 'primary.main', color: '#fff',
          display: 'grid', placeItems: 'center', fontSize: 18,
        }}
      >
        🍜
      </Box>
      <Box>
        <Typography variant="h5" sx={{ lineHeight: 1.2 }}>Nhà hàng</Typography>
        <Typography variant="body2" color="text.secondary">Nhóm 10</Typography>
      </Box>
    </Stack>
  )
}

function NoiDungMenu({ menu, dangChon, onChon }) {
  const cacNhom = [...new Set(menu.map((m) => m.nhom))]
  return (
    <Box>
      <Toolbar sx={{ px: 3 }}>
        <Logo />
      </Toolbar>
      {cacNhom.map((nhom) => (
        <List
          key={nhom}
          subheader={
            <Typography variant="body2" color="text.secondary" sx={{ px: 3, pt: 2, pb: 0.5, fontWeight: 500 }}>
              {nhom}
            </Typography>
          }
        >
          {menu
            .filter((m) => m.nhom === nhom)
            .map((m) => {
              const Icon = m.icon
              return (
                <ListItemButton
                  key={m.key}
                  selected={m.key === dangChon}
                  onClick={() => onChon(m.key)}
                  sx={{ pl: 3, py: 1 }}
                >
                  <ListItemIcon>
                    <Icon style={{ fontSize: '1rem' }} />
                  </ListItemIcon>
                  <ListItemText primary={m.ten} />
                </ListItemButton>
              )
            })}
        </List>
      ))}
    </Box>
  )
}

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
  const manHinhRong = useMediaQuery((t) => t.breakpoints.up('lg'))
  const [moMenu, setMoMenu] = useState(true)
  // Man hinh nho: menu an, bam nut moi hien; man hinh rong: menu mo san.
  useEffect(() => setMoMenu(manHinhRong), [manHinhRong])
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
  const noiDungMenu = (
    <NoiDungMenu
      menu={menu}
      dangChon={trangHienTai?.key}
      onChon={(k) => {
        setTrang(k)
        if (ketQuaVnPay) {
          window.history.replaceState(null, '', '/')
          setKetQuaVnPay(false)
        }
        if (!manHinhRong) setMoMenu(false)
      }}
    />
  )
  const tieuDe = ketQuaVnPay ? 'Kết quả VNPay' : trangHienTai?.ten

  return (
    <Box sx={{ display: 'flex', minHeight: '100vh' }}>
      <AppBar
        position="fixed"
        sx={{
          bgcolor: 'background.paper',
          borderBottom: 1,
          borderColor: 'divider',
          width: manHinhRong && moMenu ? `calc(100% - ${RONG_MENU}px)` : '100%',
          ml: manHinhRong && moMenu ? `${RONG_MENU}px` : 0,
        }}
      >
        <Toolbar sx={{ gap: 1.5 }}>
          <IconButton
            onClick={() => setMoMenu(!moMenu)}
            aria-label="Thu gọn / mở menu"
            sx={{ bgcolor: 'grey.100', borderRadius: 1, color: 'text.primary' }}
          >
            {moMenu && manHinhRong ? <MenuFoldOutlined /> : <MenuUnfoldOutlined />}
          </IconButton>
          <Box sx={{ flex: 1 }} />
          <Stack direction="row" spacing={1.25} sx={{ alignItems: 'center' }}>
            <Avatar sx={{ width: 32, height: 32, bgcolor: 'primary.lighter', color: 'primary.main', fontSize: 14 }}>
              {nguoiDung.hoTen?.split(' ').pop()?.[0]}
            </Avatar>
            <Box sx={{ display: { xs: 'none', sm: 'block' } }}>
              <Typography variant="h6" sx={{ lineHeight: 1.2 }}>{nguoiDung.hoTen}</Typography>
              <Typography variant="body2" color="text.secondary">{TEN_VAI_TRO[nguoiDung.vaiTro]}</Typography>
            </Box>
            <Tooltip title="Đăng xuất">
              <IconButton onClick={dangXuat} aria-label="Đăng xuất" sx={{ color: 'text.primary' }}>
                <LogoutOutlined />
              </IconButton>
            </Tooltip>
          </Stack>
        </Toolbar>
      </AppBar>

      {manHinhRong ? (
        <Drawer
          variant="persistent"
          open={moMenu}
          sx={{ width: moMenu ? RONG_MENU : 0, flexShrink: 0 }}
          slotProps={{ paper: { sx: { width: RONG_MENU, borderRight: 1, borderColor: 'divider' } } }}
        >
          {noiDungMenu}
        </Drawer>
      ) : (
        <Drawer
          variant="temporary"
          open={moMenu}
          onClose={() => setMoMenu(false)}
          slotProps={{ paper: { sx: { width: RONG_MENU } } }}
        >
          {noiDungMenu}
        </Drawer>
      )}

      <Box component="main" sx={{ flex: 1, minWidth: 0, p: { xs: 2, sm: 3 } }}>
        <Toolbar />
        <Breadcrumbs sx={{ mb: 0.5 }}>
          <Typography variant="h6" color="text.secondary">Trang chủ</Typography>
          <Typography variant="h6" color="text.primary">{tieuDe}</Typography>
        </Breadcrumbs>
        <Typography variant="h4" sx={{ mb: 2.5 }}>{tieuDe}</Typography>
        <div className="noi-dung">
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
        </div>
      </Box>
      <Chatbot key={nguoiDung.tenDangNhap} nguoiDung={nguoiDung} />
    </Box>
  )
}
