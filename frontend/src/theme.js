// WattVision design system tokens: graphite surfaces, cyan data accent, Inter + Fira Code.
import { createTheme } from '@mui/material/styles'

export const MAU = {
  nen: '#121212',
  beMat: '#1E1E1E',
  noi: '#252525',
  vien: '#2C2C2E',
  vienDam: '#3A3A3C',
  cyan: '#00E5FF',
  cyanSang: '#33EBFF',
  cyanDam: '#00B8CC',
  xanh: '#32D74B',
  do: '#FF453A',
  doNen: '#3A1C1C',
  chu: '#FFFFFF',
  chuPhu: '#98989D',
  chuMo: '#7C7C82',
}

const FONT_HEADING = "'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif"
const FONT_BODY = "'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif"
const FONT_MONO = "'Fira Code', ui-monospace, SFMono-Regular, Menlo, monospace"

const theme = createTheme({
  palette: {
    mode: 'dark',
    primary: {
      main: MAU.cyan,
      light: MAU.cyanSang,
      dark: MAU.cyanDam,
      contrastText: '#081418',
    },
    secondary: {
      main: MAU.xanh,
      light: '#5BE06F',
      dark: '#26A83A',
      contrastText: '#08140B',
    },
    error: {
      main: MAU.do,
      light: '#FF6961',
      dark: '#D9302A',
      contrastText: MAU.chu,
    },
    warning: {
      main: MAU.do,
      light: '#FF6961',
      dark: '#D9302A',
      contrastText: MAU.chu,
    },
    info: {
      main: MAU.cyan,
      light: MAU.cyanSang,
      dark: MAU.cyanDam,
      contrastText: '#081418',
    },
    success: {
      main: MAU.xanh,
      light: '#5BE06F',
      dark: '#26A83A',
      contrastText: '#08140B',
    },
    text: {
      primary: MAU.chu,
      secondary: MAU.chuPhu,
      disabled: 'rgba(152, 152, 157, 0.5)',
    },
    divider: MAU.vien,
    background: {
      default: MAU.nen,
      paper: MAU.beMat,
    },
    action: {
      hover: 'rgba(255, 255, 255, 0.05)',
      selected: 'rgba(0, 229, 255, 0.12)',
      focus: 'rgba(0, 229, 255, 0.2)',
    },
  },
  shape: { borderRadius: 8 },
  typography: {
    fontFamily: FONT_BODY,
    h1: { fontFamily: FONT_HEADING, fontWeight: 600, fontSize: '1.5rem', lineHeight: 1.25, letterSpacing: 0 },
    h2: { fontFamily: FONT_HEADING, fontWeight: 600, fontSize: '1.125rem', lineHeight: 1.35, letterSpacing: 0 },
    h3: { fontFamily: FONT_HEADING, fontWeight: 600, fontSize: '1rem', lineHeight: 1.4, letterSpacing: 0 },
    h4: { fontFamily: FONT_HEADING, fontWeight: 600, fontSize: '0.875rem', lineHeight: 1.45, letterSpacing: 0 },
    body1: { fontSize: '0.875rem', lineHeight: 1.6 },
    body2: { fontSize: '0.8125rem', lineHeight: 1.55 },
    button: { fontFamily: FONT_HEADING, fontWeight: 500, textTransform: 'none', letterSpacing: 0 },
    caption: { fontSize: '0.75rem', fontWeight: 400, lineHeight: 1.45 },
    overline: { fontFamily: FONT_MONO, fontSize: '0.75rem', fontWeight: 500, letterSpacing: 0, textTransform: 'none' },
  },
  components: {
    MuiButton: {
      defaultProps: { disableElevation: true },
      styleOverrides: {
        root: {
          fontFamily: FONT_HEADING,
          fontWeight: 500,
          minHeight: 40,
          borderRadius: 8,
          padding: '8px 16px',
          '&:focus-visible': { outline: '2px solid #00E5FF', outlineOffset: 2 },
        },
      },
    },
    MuiAppBar: { defaultProps: { elevation: 0, color: 'inherit' } },
    MuiTooltip: {
      styleOverrides: {
        tooltip: {
          backgroundColor: MAU.noi,
          color: MAU.chu,
          border: `1px solid ${MAU.vien}`,
          borderRadius: 8,
          padding: '8px 12px',
          fontFamily: FONT_BODY,
          fontSize: 12,
          lineHeight: 1.4,
          maxWidth: 260,
        },
      },
    },
  },
})

export default theme
