// KAN-26: theme theo mau Mantis free (codedthemes, giay phep MIT) - mau Ant Design, font Public Sans.
import { createTheme } from '@mui/material/styles'

export const MAU = {
  chinh: '#1677ff',
  chinhNhat: '#e6f4ff',
  chinhDam: '#0958d9',
  nen: '#fafafb',
  vien: '#f0f0f0',
  chu: '#262626',
  phu: '#8c8c8c',
}

const theme = createTheme({
  palette: {
    primary: { main: MAU.chinh, light: '#69b1ff', dark: MAU.chinhDam, lighter: MAU.chinhNhat, contrastText: '#fff' },
    secondary: { main: '#8c8c8c', light: '#d9d9d9', dark: '#595959', contrastText: '#fff' },
    error: { main: '#ff4d4f', light: '#ffa39e', dark: '#cf1322', lighter: '#fff1f0', contrastText: '#fff' },
    warning: { main: '#faad14', light: '#ffd666', dark: '#d48806', lighter: '#fffbe6', contrastText: '#fff' },
    success: { main: '#52c41a', light: '#95de64', dark: '#389e0d', lighter: '#f6ffed', contrastText: '#fff' },
    text: { primary: MAU.chu, secondary: MAU.phu, disabled: '#bfbfbf' },
    divider: MAU.vien,
    background: { default: MAU.nen, paper: '#fff' },
  },
  shape: { borderRadius: 4 },
  typography: {
    fontFamily: `'Public Sans', sans-serif`,
    h4: { fontWeight: 600, fontSize: '1.5rem' },
    h5: { fontWeight: 600, fontSize: '1rem' },
    h6: { fontWeight: 400, fontSize: '0.875rem' },
    body1: { fontSize: '0.875rem' },
    body2: { fontSize: '0.75rem' },
    button: { textTransform: 'none' },
  },
  components: {
    MuiButton: { defaultProps: { disableElevation: true }, styleOverrides: { root: { fontWeight: 400 } } },
    MuiAppBar: { defaultProps: { elevation: 0, color: 'inherit' } },
    MuiListItemButton: {
      styleOverrides: {
        root: {
          '&.Mui-selected': {
            color: MAU.chinh,
            backgroundColor: MAU.chinhNhat,
            borderRight: `2px solid ${MAU.chinh}`,
            '& .MuiListItemIcon-root': { color: MAU.chinh },
            '&:hover': { backgroundColor: MAU.chinhNhat },
          },
        },
      },
    },
    MuiListItemIcon: { styleOverrides: { root: { minWidth: 28, color: MAU.chu } } },
  },
})

export default theme
