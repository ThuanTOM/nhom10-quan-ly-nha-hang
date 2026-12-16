import { useState } from 'react'
import { EyeInvisibleOutlined, EyeOutlined } from '@ant-design/icons'
import Alert from '@mui/material/Alert'
import Box from '@mui/material/Box'
import Button from '@mui/material/Button'
import Card from '@mui/material/Card'
import IconButton from '@mui/material/IconButton'
import InputAdornment from '@mui/material/InputAdornment'
import InputLabel from '@mui/material/InputLabel'
import OutlinedInput from '@mui/material/OutlinedInput'
import Stack from '@mui/material/Stack'
import Typography from '@mui/material/Typography'
import { goiApi, luuToken } from '../api'

// KAN-26: trang dang nhap theo bo cuc trang Login cua Mantis.
export default function DangNhap({ onDangNhap }) {
  const [tenDangNhap, setTenDangNhap] = useState('')
  const [matKhau, setMatKhau] = useState('')
  const [hienMatKhau, setHienMatKhau] = useState(false)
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
    <Box
      sx={{
        minHeight: '100vh',
        display: 'flex',
        flexDirection: 'column',
        bgcolor: 'background.default',
        backgroundImage:
          'radial-gradient(circle at 15% 20%, #e6f4ff 0, transparent 35%), radial-gradient(circle at 85% 80%, #e6f4ff 0, transparent 35%)',
      }}
    >
      <Stack direction="row" spacing={1.25} sx={{ alignItems: 'center', p: 3 }}>
        <Box
          sx={{
            width: 34, height: 34, borderRadius: 1, bgcolor: 'primary.main', color: '#fff',
            display: 'grid', placeItems: 'center', fontSize: 18,
          }}
        >
          🍜
        </Box>
        <Typography variant="h5">Nhà hàng Nhóm 10</Typography>
      </Stack>

      <Box sx={{ flex: 1, display: 'grid', placeItems: 'center', p: 2 }}>
        <Card
          variant="outlined"
          sx={{ width: '100%', maxWidth: 475, p: { xs: 2.5, sm: 4 }, borderRadius: 2, boxShadow: '0 2px 14px rgba(0,0,0,.06)' }}
        >
          <Stack component="form" onSubmit={guiForm} spacing={2.5}>
            <Box>
              <Typography variant="h4">Đăng nhập</Typography>
              <Typography color="text.secondary" sx={{ mt: 0.5 }}>
                Đăng nhập để bắt đầu ca làm việc
              </Typography>
            </Box>

            <Stack spacing={1}>
              <InputLabel htmlFor="ten-dang-nhap">Tên đăng nhập</InputLabel>
              <OutlinedInput
                id="ten-dang-nhap"
                value={tenDangNhap}
                onChange={(e) => setTenDangNhap(e.target.value)}
                placeholder="Nhập tên đăng nhập"
                autoFocus
                fullWidth
              />
            </Stack>

            <Stack spacing={1}>
              <InputLabel htmlFor="mat-khau">Mật khẩu</InputLabel>
              <OutlinedInput
                id="mat-khau"
                type={hienMatKhau ? 'text' : 'password'}
                value={matKhau}
                onChange={(e) => setMatKhau(e.target.value)}
                placeholder="Nhập mật khẩu"
                fullWidth
                endAdornment={
                  <InputAdornment position="end">
                    <IconButton
                      aria-label={hienMatKhau ? 'Ẩn mật khẩu' : 'Hiện mật khẩu'}
                      onClick={() => setHienMatKhau(!hienMatKhau)}
                      edge="end"
                      size="small"
                    >
                      {hienMatKhau ? <EyeOutlined /> : <EyeInvisibleOutlined />}
                    </IconButton>
                  </InputAdornment>
                }
              />
            </Stack>

            {loi && <Alert severity="error">{loi}</Alert>}

            <Button type="submit" variant="contained" size="large" fullWidth disabled={dangGui}>
              {dangGui ? 'Đang đăng nhập...' : 'Đăng nhập'}
            </Button>
          </Stack>
        </Card>
      </Box>

      <Typography variant="body2" color="text.secondary" sx={{ textAlign: 'center', p: 2 }}>
        Đồ án Công nghệ phần mềm – Nhóm 10 · Giao diện dựa trên mẫu Mantis (MIT)
      </Typography>
    </Box>
  )
}
