// Dark Gold design system tokens: warm espresso surfaces, orange-gold accent, Inter.
import { createTheme } from '@mui/material/styles'

export const MAU = {
  nen: '#14120F',
  sidebar: '#191612',
  beMat: '#1E1A16',
  noi: '#262019',
  vien: '#2E251C',
  vienDam: '#443528',
  accent: '#FF9F29',
  accentSang: '#FFB454',
  accentDam: '#C58A45',
  vang: '#C58A45',
  xanh: '#10B981',
  do: '#F05252',
  doNen: '#331C1A',
  chu: '#FFFFFF',
  chuPhu: '#8E7A68',
  chuMo: '#6F6052',
  chuMem: '#E8DDD1',
}

const FONT_HEADING = "'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif"
const FONT_BODY = "'Inter', system-ui, -apple-system, 'Segoe UI', sans-serif"

const theme = createTheme({
  palette: {
    mode: 'dark',
    primary: {
      main: MAU.accent,
      light: MAU.accentSang,
      dark: MAU.accentDam,
      contrastText: '#1A1208',
    },
    secondary: {
      main: MAU.xanh,
      light: '#34D399',
      dark: '#059669',
      contrastText: '#1A1208',
    },
    error: {
      main: MAU.do,
      light: '#F87171',
      dark: '#DC2626',
      contrastText: MAU.chu,
    },
    warning: {
      main: MAU.accent,
      light: MAU.accentSang,
      dark: MAU.accentDam,
      contrastText: '#1A1208',
    },
    info: {
      main: MAU.accent,
      light: MAU.accentSang,
      dark: MAU.accentDam,
      contrastText: '#1A1208',
    },
    success: {
      main: MAU.xanh,
      light: '#34D399',
      dark: '#059669',
      contrastText: '#1A1208',
    },
    text: {
      primary: MAU.chu,
      secondary: MAU.chuPhu,
      disabled: 'rgba(142, 122, 104, 0.5)',
    },
    divider: MAU.vien,
    background: {
      default: MAU.nen,
      paper: MAU.beMat,
    },
    action: {
      hover: 'rgba(255, 159, 41, 0.06)',
      selected: 'rgba(255, 159, 41, 0.14)',
      focus: 'rgba(255, 159, 41, 0.22)',
    },
  },
  shape: { borderRadius: 8 },
  typography: {
    fontFamily: FONT_BODY,
    h1: { fontFamily: FONT_HEADING, fontWeight: 700, fontSize: '1.5rem', lineHeight: 1.25, letterSpacing: 0 },
    h2: { fontFamily: FONT_HEADING, fontWeight: 600, fontSize: '1.125rem', lineHeight: 1.35, letterSpacing: 0 },
    h3: { fontFamily: FONT_HEADING, fontWeight: 600, fontSize: '0.875rem', lineHeight: 1.4, letterSpacing: 0 },
    h4: { fontFamily: FONT_HEADING, fontWeight: 600, fontSize: '0.875rem', lineHeight: 1.45, letterSpacing: 0 },
    body1: { fontSize: '0.875rem', lineHeight: 1.6 },
    body2: { fontSize: '0.8125rem', lineHeight: 1.55 },
    button: { fontFamily: FONT_HEADING, fontWeight: 500, textTransform: 'none', letterSpacing: 0 },
    caption: { fontSize: '0.75rem', fontWeight: 400, lineHeight: 1.45 },
    overline: { fontFamily: FONT_BODY, fontSize: '0.75rem', fontWeight: 600, letterSpacing: '0.06em', textTransform: 'none' },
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
          '&:focus-visible': { outline: `2px solid ${MAU.accent}`, outlineOffset: 2 },
        },
      },
    },
    MuiAppBar: { defaultProps: { elevation: 0, color: 'inherit' } },
    MuiTooltip: {
      styleOverrides: {
        tooltip: {
          backgroundColor: '#14110E',
          color: MAU.chu,
          border: `1px solid ${MAU.vienDam}`,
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
