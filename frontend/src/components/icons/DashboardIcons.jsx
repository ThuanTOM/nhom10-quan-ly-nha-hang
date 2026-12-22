/**
 * Inline vector icons for the upgraded dashboard (kept from dashboard_pack).
 * Inline JSX so small glyphs can inherit `currentColor` without extra plugins.
 */

/** Phosphor `ph-house` (Regular) — https://www.shadcn.io/icon/ph-house */
export function PhHouseIcon({ size = 14, className = '' }) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 256 256"
      width={size}
      height={size}
      fill="currentColor"
      className={className}
      aria-hidden="true"
    >
      <path d="M219.31,108.68l-80-80a16,16,0,0,0-22.62,0l-80,80A15.87,15.87,0,0,0,32,120v96a8,8,0,0,0,8,8h64a8,8,0,0,0,8-8V160h32v56a8,8,0,0,0,8,8h64a8,8,0,0,0,8-8V120A15.87,15.87,0,0,0,219.31,108.68ZM208,208H160V152a8,8,0,0,0-8-8H104a8,8,0,0,0-8,8v56H48V120l80-80,80,80Z" />
    </svg>
  )
}

/** Logo trang "Tổng quan" — bát tô nóng bốc khói + muỗng (tong_quan.svg) */
export function TongQuanBowlIcon({ size = 30, className = '' }) {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      viewBox="0 0 64 64"
      width={size}
      height={size}
      fill="none"
      className={className}
      aria-hidden="true"
    >
      <defs>
        <linearGradient id="duTqStroke" x1="12" y1="8" x2="52" y2="58" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stopColor="#ffc15e" />
          <stop offset="55%" stopColor="#f59e0b" />
          <stop offset="100%" stopColor="#d97706" />
        </linearGradient>
        <radialGradient id="duTqFill" cx="55%" cy="40%" r="70%">
          <stop offset="0%" stopColor="#855825" stopOpacity="0.72" />
          <stop offset="65%" stopColor="#4d3217" stopOpacity="0.58" />
          <stop offset="100%" stopColor="#22170d" stopOpacity="0.82" />
        </radialGradient>
        <linearGradient id="duTqSteam" x1="32" y1="8" x2="32" y2="26" gradientUnits="userSpaceOnUse">
          <stop offset="0%" stopColor="#ffd080" />
          <stop offset="100%" stopColor="#f08f1c" />
        </linearGradient>
      </defs>
      <path d="M23 25.5 C21 21.5, 25.2 18.2, 22.8 13.5" stroke="url(#duTqSteam)" strokeWidth="2.8" strokeLinecap="round" />
      <path d="M32 23.5 C29.8 19, 34.4 15, 31.8 9.5" stroke="url(#duTqSteam)" strokeWidth="2.8" strokeLinecap="round" />
      <path d="M41 25.5 C39 21.5, 43.2 18.2, 40.8 13.5" stroke="url(#duTqSteam)" strokeWidth="2.8" strokeLinecap="round" />
      <path d="M39.5 32.5 L50.8 21.2" stroke="url(#duTqStroke)" strokeWidth="3.6" strokeLinecap="round" />
      <path
        d="M10.5 32 H53.5 C53.2 44.2, 45.2 51.6, 38.8 53 L38.8 56.2 C38.8 57.5, 37.8 58.4, 36.6 58.4 H27.4 C26.2 58.4, 25.2 57.5, 25.2 56.2 L25.2 53 C18.8 51.6, 10.8 44.2, 10.5 32 Z"
        fill="url(#duTqFill)"
        stroke="url(#duTqStroke)"
        strokeWidth="3.2"
        strokeLinejoin="round"
      />
      <path d="M44.5 38 C43.8 42.8, 41.2 46.2, 37.8 48" stroke="#ffe0a3" strokeWidth="2" strokeLinecap="round" opacity="0.62" />
      <path d="M17.5 38 C18.2 41.8, 20.2 44.8, 23 46.8" stroke="#ffd28a" strokeWidth="1.6" strokeLinecap="round" opacity="0.22" />
    </svg>
  )
}

/** Icons for the "Thao tác nhanh" panel */
function QuickIcon({ size = 20, className = '', children }) {
  return (
    <svg
      viewBox="0 0 24 24"
      width={size}
      height={size}
      fill="none"
      stroke="currentColor"
      strokeWidth="1.7"
      strokeLinecap="round"
      strokeLinejoin="round"
      className={className}
      aria-hidden="true"
    >
      {children}
    </svg>
  )
}

export function QuickTableLayoutIcon(props) {
  return (
    <QuickIcon {...props}>
      <path d="M3 7v11" />
      <path d="M3 12h4v6" />
      <path d="M21 7v11" />
      <path d="M21 12h-4v6" />
      <path d="M7 10h10" />
      <path d="M12 10v8" />
      <path d="M9.5 18h5" />
    </QuickIcon>
  )
}

export function QuickRevenueReportIcon(props) {
  return (
    <QuickIcon {...props}>
      <path d="M4 20v-4" />
      <path d="M9 20v-6" />
      <path d="M14 20v-8" />
      <path d="M19 20V10" />
      <path d="M3.5 12.5 L8.5 8 L12.5 11 L19.5 4.5" />
      <path d="M15.5 4.5h4v4" />
    </QuickIcon>
  )
}

/** Lồng bàn (cloche) bốc khói — icon "Thực đơn" */
export function QuickMenuClocheIcon(props) {
  return (
    <QuickIcon {...props}>
      <path d="M9 6.5c-.5-1 .5-1.6 0-2.5" />
      <path d="M12 6c-.5-1 .5-1.8 0-2.8" />
      <path d="M15 6.5c-.5-1 .5-1.6 0-2.5" />
      <path d="M10.5 10.5a1.5 1.5 0 0 1 3 0" />
      <path d="M4.5 17a7.5 6.5 0 0 1 15 0z" />
      <path d="M3 19.5h18" />
    </QuickIcon>
  )
}

export function QuickAreaTableIcon(props) {
  return (
    <QuickIcon {...props}>
      <rect x="4" y="4" width="5.5" height="5.5" rx="1.2" />
      <rect x="14.5" y="4" width="5.5" height="5.5" rx="1.2" />
      <path d="M12 4v6" />
      <path d="M4 13h4v6" />
      <path d="M4 10v9" />
      <path d="M20 10v9" />
      <path d="M20 13h-4v6" />
      <path d="M8.5 13h7" />
      <path d="M12 13v6" />
    </QuickIcon>
  )
}

export function QuickStaffIcon(props) {
  return (
    <QuickIcon {...props}>
      <circle cx="12" cy="8" r="3.6" />
      <path d="M5 19.5c0-3.2 3.1-5.5 7-5.5s7 2.3 7 5.5" />
      <path d="M12 14v2.5" />
      <path d="M9.5 19.5v-1.2" />
      <path d="M14.5 19.5v-1.2" />
    </QuickIcon>
  )
}

export function QuickKitchenDisplayIcon(props) {
  return (
    <QuickIcon {...props}>
      <rect x="3" y="4.5" width="18" height="12.5" rx="2" />
      <path d="M9.5 11.2c-.8 0-1.4-.6-1.4-1.3 0-.8.7-1.4 1.5-1.3.4-.9 1.4-1.4 2.4-1.4s2 .5 2.4 1.4c.8-.1 1.5.5 1.5 1.3 0 .7-.6 1.3-1.4 1.3v2.1h-5v-2.1Z" />
      <path d="M12 17v2.8" />
      <path d="M8.5 19.8h7" />
    </QuickIcon>
  )
}

export function ChevronRightIcon({ size = 16, className = '' }) {
  return (
    <svg
      viewBox="0 0 24 24"
      width={size}
      height={size}
      fill="none"
      stroke="currentColor"
      strokeWidth="2.1"
      strokeLinecap="round"
      strokeLinejoin="round"
      className={className}
      aria-hidden="true"
    >
      <path d="M9 6l6 6-6 6" />
    </svg>
  )
}
