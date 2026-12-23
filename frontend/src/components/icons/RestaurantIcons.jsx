function BaseIcon({
  size = 32,
  color = 'currentColor',
  strokeWidth = 2.4,
  children,
  ...props
}) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 48 48"
      fill="none"
      stroke={color}
      strokeWidth={strokeWidth}
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden={props['aria-label'] ? undefined : true}
      {...props}
    >
      {children}
    </svg>
  );
}

/** Shared bistro pedestal table + side chairs used in icons 3, 6, and 14 */
function BistroTableAndChairs({ yOffset = 0 }) {
  return (
    <g transform={`translate(0, ${yOffset})`}>
      {/* Left chair */}
      <path d="M6.5 18.5 L9 29.5 L14.5 29.5" />
      <path d="M9 29.5 L8 38" />
      <path d="M14 29.5 L14 38" />
      {/* Center pedestal table */}
      <path d="M17 24.5 L31 24.5" />
      <path d="M24 24.5 L24 38" />
      <path d="M19.5 38 L28.5 38" />
      {/* Right chair */}
      <path d="M41.5 18.5 L39 29.5 L33.5 29.5" />
      <path d="M39 29.5 L40 38" />
      <path d="M34 29.5 L34 38" />
    </g>
  );
}

/** 1. LOGO NHÀ HÀNG — Restaurant Logo */
export function RestaurantLogoIcon({ strokeWidth = 2.2, ...props }) {
  return (
    <BaseIcon strokeWidth={strokeWidth} {...props}>
      {/* Steam wisps */}
      <path d="M15 16.5 C13.6 14 16.4 11.8 15 9.5" />
      <path d="M20 16.5 C18.6 14 21.4 11.8 20 9.5" />
      <path d="M25 16.5 C23.6 14 26.4 11.8 25 9.5" />
      {/* Chopsticks */}
      <line x1="36.5" y1="10" x2="26" y2="23.5" />
      <line x1="40.5" y1="13" x2="29.5" y2="24" />
      {/* Back bowl rim (broken around chopsticks) */}
      <path d="M9 23.5 C9.5 20.2 16 18.8 24 18.8 C25.5 18.8 26.8 18.9 28 19" />
      <path d="M35.5 20.5 C37.8 21.3 39 22.3 39 23.5" />
      {/* Noodles */}
      <path d="M12.5 24 C15.2 21 18.2 25 21.5 22.2 C23.8 20.5 25.8 23.2 28.2 22" />
      <path d="M15.5 24.8 C18.2 22.6 21 25.2 24 23.4" />
      {/* Front bowl lip & double rim */}
      <path d="M9 23.5 C13 26.8 35 26.8 39 23.5" />
      <path d="M10.2 27.2 C14.5 29.8 33.5 29.8 37.8 27.2" />
      {/* Bowl body & pedestal foot */}
      <path d="M9 23.5 C9 31.5 13 36.8 18 38.2 L30 38.2 C35 36.8 39 31.5 39 23.5" />
      <path d="M18 38.2 L18.5 40.2 C18.7 40.8 19.2 41 20 41 L28 41 C28.8 41 29.3 40.8 29.5 40.2 L30 38.2" />
    </BaseIcon>
  );
}

/** 2. Tổng quan — Overview */
export function OverviewIcon(props) {
  return (
    <BaseIcon {...props}>
      {/* Double-ring horseshoe dial */}
      <path d="M11.4 38.6 A16.5 16.5 0 1 1 36.6 38.6 L33.6 36.0 A12.5 12.5 0 1 0 14.4 36.0 Z" />
      {/* Radial gauge ticks */}
      <line x1="7.5" y1="28" x2="11.5" y2="28" />
      <line x1="12.3" y1="16.3" x2="15.2" y2="19.2" />
      <line x1="24" y1="11.5" x2="24" y2="15.5" />
      <line x1="35.7" y1="16.3" x2="32.8" y2="19.2" />
      <line x1="40.5" y1="28" x2="36.5" y2="28" />
      {/* Needle & center pivot */}
      <path d="M24.2 25.4 L32.2 19.8 L26.6 27.8" />
      <circle cx="24" cy="28" r="2.6" />
    </BaseIcon>
  );
}

/** 3. Sơ đồ bàn — Table Layout */
export function TableLayoutIcon(props) {
  return (
    <BaseIcon {...props}>
      <BistroTableAndChairs yOffset={-4} />
    </BaseIcon>
  );
}

/** 4. Bếp — Kitchen */
export function KitchenIcon(props) {
  return (
    <BaseIcon {...props}>
      <path d="M15 31 C11 29.5 9 25 10.5 21 C11.5 18 14.5 16 17.5 16.5 C18.5 11.8 21 9.5 24 9.5 C27 9.5 29.5 11.8 30.5 16.5 C33.5 16 36.5 18 37.5 21 C39 25 37 29.5 33 31 L33 37 C33 38 32.3 38.5 31.2 38.5 L16.8 38.5 C15.7 38.5 15 38 15 37 Z" />
      <line x1="15" y1="31.5" x2="33" y2="31.5" />
      {/* Inner steam wisps */}
      <path d="M19 27.8 C17.8 25.8 20.2 23.8 19 21.8" />
      <path d="M24 27.8 C22.8 25.8 25.2 23.8 24 21.8" />
      <path d="M29 27.8 C27.8 25.8 30.2 23.8 29 21.8" />
    </BaseIcon>
  );
}

/** 5. Báo cáo — Reports */
export function ReportsIcon({ strokeWidth = 2.2, ...props }) {
  return (
    <BaseIcon strokeWidth={strokeWidth} {...props}>
      <line x1="8" y1="39" x2="40" y2="39" />
      <rect x="10.5" y="31" width="4.5" height="8" rx="0.8" />
      <rect x="18" y="26" width="4.5" height="13" rx="0.8" />
      <rect x="25.5" y="28.5" width="4.5" height="10.5" rx="0.8" />
      <rect x="33" y="21.5" width="4.5" height="17.5" rx="0.8" />
      {/* Rising trend arrow */}
      <path d="M11 24.5 L19.5 17 L26.5 21.5 L37.5 10.5" />
      <path d="M31.5 10.5 L37.5 10.5 L37.5 16.5" />
    </BaseIcon>
  );
}

/** 6. Quản lý bàn — Table Management */
export function TableManagementIcon(props) {
  return (
    <BaseIcon {...props}>
      {/* Seated guest */}
      <circle cx="24" cy="13" r="3.5" />
      <path d="M17.5 26 C17.5 21 20.2 18.8 24 18.8 C27.8 18.8 30.5 21 30.5 26" />
      <BistroTableAndChairs yOffset={1.5} />
    </BaseIcon>
  );
}

/** 7. Thực đơn — Menu */
export function MenuIcon({ color = 'currentColor', ...props }) {
  return (
    <BaseIcon color={color} {...props}>
      {/* Clipboard clip & hanger */}
      <path d="M21.5 8 C21.5 6.3 26.5 6.3 26.5 8" />
      <rect x="18" y="8" width="12" height="5.5" rx="1.6" />
      {/* Board outline */}
      <path d="M18 10.5 L14 10.5 C12.3 10.5 11 11.8 11 13.5 L11 38 C11 39.7 12.3 41 14 41 L34 41 C35.7 41 37 39.7 37 38 L37 13.5 C37 11.8 35.7 10.5 34 10.5 L30 10.5" />
      {/* Menu items */}
      <circle cx="17" cy="19.5" r="1.2" fill={color} stroke="none" />
      <line x1="21.5" y1="19.5" x2="31" y2="19.5" />
      <circle cx="17" cy="24.5" r="1.2" fill={color} stroke="none" />
      <line x1="21.5" y1="24.5" x2="29" y2="24.5" />
      <circle cx="17" cy="29.5" r="1.2" fill={color} stroke="none" />
      <line x1="21.5" y1="29.5" x2="31" y2="29.5" />
      <circle cx="17" cy="34.5" r="1.2" fill={color} stroke="none" />
      <line x1="21.5" y1="34.5" x2="28" y2="34.5" />
    </BaseIcon>
  );
}

/** 8. Nhân viên — Staff / Employees */
export function StaffIcon(props) {
  return (
    <BaseIcon {...props}>
      {/* Head & hair contour */}
      <path d="M17.5 16.5 C17.5 11.2 20.2 8.5 24 8.5 C27.8 8.5 30.5 11.2 30.5 16.5 C30.5 21.5 27.6 25 24 25 C20.4 25 17.5 21.5 17.5 16.5 Z" />
      <path d="M17.8 15.5 C19.5 13.4 22.2 14.3 25.8 11.6 C27.5 13.4 29 14.3 30.2 15" />
      {/* Neck & shoulders */}
      <line x1="21.2" y1="24.2" x2="21.2" y2="26.8" />
      <line x1="26.8" y1="24.2" x2="26.8" y2="26.8" />
      <path d="M11 39.5 L11 34.5 C11 30.8 14.2 28.5 19.2 27.2 L21.2 26.8" />
      <path d="M37 39.5 L37 34.5 C37 30.8 33.8 28.5 28.8 27.2 L26.8 26.8" />
      {/* Collared uniform */}
      <path d="M21.2 26.8 L18.8 29.8 L24 33 L29.2 29.8 L26.8 26.8" />
      <line x1="24" y1="33" x2="24" y2="39" />
    </BaseIcon>
  );
}

/** 9. Thông báo — Notifications */
export function NotificationsIcon({
  badgeCount = 3,
  badgeColor = '#E53935',
  ...props
}) {
  const showBadge = badgeCount !== null && badgeCount !== '' && badgeCount !== 0;

  return (
    <BaseIcon {...props}>
      {/* Bell loop, body & clapper */}
      <path d="M21.5 11.5 C21.5 9.2 22.6 8 24 8 C25.4 8 26.5 9.2 26.5 11.5" />
      <path d="M24 11.5 C18 11.5 15 16.5 15 22.5 C15 28.2 13 31 11.5 32.5 C10.8 33.2 11.3 34.5 12.3 34.5 L35.7 34.5 C36.7 34.5 37.2 33.2 36.5 32.5 C35 31 33 28.2 33 22.5 C33 16.5 30 11.5 24 11.5 Z" />
      <path d="M20.5 34.5 A3.5 3.5 0 0 0 27.5 34.5" />
      {/* Notification badge */}
      {showBadge && (
        <g>
          <circle cx="34" cy="14" r="7.5" fill={badgeColor} stroke="none" />
          <text
            x="34"
            y="14"
            dy="0.34em"
            textAnchor="middle"
            fill="#FFFFFF"
            stroke="none"
            fontSize="9.5"
            fontWeight="700"
            fontFamily="system-ui, -apple-system, BlinkMacSystemFont, sans-serif"
          >
            {badgeCount}
          </text>
        </g>
      )}
    </BaseIcon>
  );
}

/** 10. Đăng xuất — Log Out */
export function LogOutIcon({ color = 'currentColor', ...props }) {
  return (
    <BaseIcon color={color} {...props}>
      {/* Outer door frame */}
      <path d="M10 12 C10 10.6 11.1 9.5 12.5 9.5 L26.5 9.5 C27.9 9.5 29 10.6 29 12 L29 16.5" />
      <path d="M22 38.5 L26.5 38.5 C27.9 38.5 29 37.4 29 36 L29 32" />
      {/* Open swinging door leaf */}
      <path d="M10 10.5 L19.8 13.5 C21.1 13.9 22 15.1 22 16.5 L22 39.8 C22 40.9 21 41.6 20 41.3 L11.5 38.8 C10.6 38.5 10 37.7 10 36.8 Z" />
      <circle cx="18.2" cy="27.5" r="1.25" fill={color} stroke="none" />
      {/* Exit arrow */}
      <line x1="26" y1="24.2" x2="39" y2="24.2" />
      <path d="M33.5 18.8 L39 24.2 L33.5 29.6" />
    </BaseIcon>
  );
}

/** 11. Làm mới — Refresh */
export function RefreshIcon({ color = 'currentColor', ...props }) {
  return (
    <BaseIcon color={color} {...props}>
      {/* Top clockwise arc & arrowhead */}
      <path d="M10.2 21.6 A14 14 0 0 1 37.2 19.2" />
      <path d="M33.2 17.6 L37.2 19.2 L38.6 15.2" />
      {/* Trailing dotted arc */}
      <circle cx="37.7" cy="26.9" r="1.25" fill={color} stroke="none" />
      <circle cx="36.2" cy="30.8" r="1.25" fill={color} stroke="none" />
      <circle cx="33.7" cy="34.1" r="1.25" fill={color} stroke="none" />
      <circle cx="30.4" cy="36.5" r="1.25" fill={color} stroke="none" />
      {/* Bottom-left clockwise arc & arrowhead */}
      <path d="M26.4 37.8 A14 14 0 0 1 10.8 28.8" />
      <path d="M14.8 30.4 L10.8 28.8 L9.4 32.8" />
    </BaseIcon>
  );
}

/** 12. Doanh thu — Revenue Trend */
export function RevenueTrendIcon(props) {
  return (
    <BaseIcon {...props}>
      {/* Rising trend arrow */}
      <path d="M15.5 21.5 L23 14.5 L26.5 18.5 L36.5 9.5" />
      <path d="M30.5 9.5 L36.5 9.5 L36.5 15.5" />
      {/* Bowl & foot */}
      <path d="M11 26 L37 26 C37 32.8 31.2 37.5 24 37.5 C16.8 37.5 11 32.8 11 26 Z" />
      <path d="M18.5 36.4 L18.5 39 C18.5 39.6 19 40 19.6 40 L28.4 40 C29 40 29.5 39.6 29.5 39 L29.5 36.4" />
    </BaseIcon>
  );
}

/** 13. Hóa đơn — Receipt / Invoices */
export function ReceiptIcon(props) {
  return (
    <BaseIcon {...props}>
      <path d="M12 11.5 L15 8.5 L18 11.5 L21 8.5 L24 11.5 L27 8.5 L30 11.5 L33 8.5 L36 11.5 L36 36.5 L33 39.5 L30 36.5 L27 39.5 L24 36.5 L21 39.5 L18 36.5 L15 39.5 L12 36.5 Z" />
      <line x1="17" y1="17.5" x2="31" y2="17.5" />
      <line x1="17" y1="22.5" x2="25" y2="22.5" />
      <line x1="28.5" y1="22.5" x2="31" y2="22.5" />
      <line x1="17" y1="27.5" x2="25" y2="27.5" />
      <line x1="28.5" y1="27.5" x2="31" y2="27.5" />
      <line x1="17" y1="32" x2="23.5" y2="32" />
      <line x1="28.5" y1="32" x2="31" y2="32" />
    </BaseIcon>
  );
}

/** 14. Bàn hoạt động — Active Tables */
export function ActiveTablesIcon({ strokeWidth = 2.4, ...props }) {
  const utensilStroke = strokeWidth * 0.85;
  return (
    <BaseIcon strokeWidth={strokeWidth} {...props}>
      {/* Fork */}
      <g strokeWidth={utensilStroke}>
        <line x1="17.8" y1="9" x2="17.8" y2="13.5" />
        <line x1="20" y1="9" x2="20" y2="13.5" />
        <line x1="22.2" y1="9" x2="22.2" y2="13.5" />
        <path d="M17.8 13.5 C17.8 15.8 22.2 15.8 22.2 13.5" />
        <line x1="20" y1="15.3" x2="20" y2="21.5" />
        {/* Spoon */}
        <ellipse cx="28" cy="12.5" rx="2.7" ry="3.6" />
        <line x1="28" y1="16.1" x2="28" y2="21.5" />
      </g>
      <BistroTableAndChairs yOffset={1.5} />
    </BaseIcon>
  );
}

/** 15. Món đang bán — Dishes on Sale */
export function DishesOnSaleIcon(props) {
  return (
    <BaseIcon {...props}>
      {/* Steam wisps */}
      <path d="M18 17 C16.8 14.5 19.2 12 18 9.5" />
      <path d="M24 16 C22.8 13.5 25.2 11 24 8.5" />
      <path d="M30 17 C28.8 14.5 31.2 12 30 9.5" />
      {/* Cloche knob, dome & reflection */}
      <circle cx="24" cy="21.2" r="2.3" />
      <path d="M12 35.5 A12 12 0 0 1 36 35.5" />
      <path d="M16.5 30.5 C17.5 27.5 19.5 26 22 25.5" />
      {/* Serving platter */}
      <line x1="8" y1="35.5" x2="40" y2="35.5" />
      <path d="M10 35.5 C10.5 38.5 13 39.2 16 39.2 L32 39.2 C35 39.2 37.5 38.5 38 35.5" />
    </BaseIcon>
  );
}

/** 16. Quản lý khu vực & bàn — Area & Table Management */
export function AreaTableManagementIcon({
  color = 'currentColor',
  strokeWidth = 2.1,
  ...props
}) {
  return (
    <BaseIcon color={color} strokeWidth={strokeWidth} {...props}>
      {/* Dashed crosshair dividers */}
      <line x1="24" y1="8" x2="24" y2="12" />
      <line x1="24" y1="16" x2="24" y2="32" />
      <line x1="24" y1="36" x2="24" y2="40" />
      <line x1="8" y1="24" x2="12" y2="24" />
      <line x1="16" y1="24" x2="32" y2="24" />
      <line x1="36" y1="24" x2="40" y2="24" />
      {/* Top-left square table + tucked chair */}
      <rect x="9.5" y="8.5" width="8" height="6.5" rx="1.5" />
      <path d="M9.5 18.8 C11 17.3 16 17.3 17.5 18.8" />
      {/* Top-right square table + tucked chair */}
      <rect x="30.5" y="8.5" width="8" height="6.5" rx="1.5" />
      <path d="M30.5 18.8 C32 17.3 37 17.3 38.5 18.8" />
      {/* Bottom-left round table + 4 chairs */}
      <circle cx="13.5" cy="34.5" r="3" />
      <circle cx="8.6" cy="29.6" r="1.15" fill={color} stroke="none" />
      <circle cx="18.4" cy="29.6" r="1.15" fill={color} stroke="none" />
      <circle cx="8.6" cy="39.4" r="1.15" fill={color} stroke="none" />
      <circle cx="18.4" cy="39.4" r="1.15" fill={color} stroke="none" />
      {/* Bottom-right round table + 4 chairs */}
      <circle cx="34.5" cy="34.5" r="3" />
      <circle cx="29.6" cy="29.6" r="1.15" fill={color} stroke="none" />
      <circle cx="39.4" cy="29.6" r="1.15" fill={color} stroke="none" />
      <circle cx="29.6" cy="39.4" r="1.15" fill={color} stroke="none" />
      <circle cx="39.4" cy="39.4" r="1.15" fill={color} stroke="none" />
    </BaseIcon>
  );
}

/** 17. Màn hình bếp — Kitchen Display Screen */
export function KitchenDisplayIcon({ strokeWidth = 2.4, ...props }) {
  return (
    <BaseIcon strokeWidth={strokeWidth} {...props}>
      {/* Monitor frame & stand */}
      <rect x="7.5" y="10" width="33" height="23" rx="3" />
      <line x1="7.5" y1="28.5" x2="40.5" y2="28.5" />
      <line x1="24" y1="33" x2="24" y2="39" />
      <line x1="16" y1="39" x2="32" y2="39" />
      {/* Chef hat inside screen */}
      <g strokeWidth={strokeWidth * 0.8}>
        <path d="M19.5 22.8 C17.5 22 16.5 19.8 17.5 17.8 C18.2 16.5 19.6 15.8 20.8 16 C21.5 13.8 22.6 12.8 24 12.8 C25.4 12.8 26.5 13.8 27.2 16 C28.4 15.8 29.8 16.5 30.5 17.8 C31.5 19.8 30.5 22 28.5 22.8 L28.5 25.5 L19.5 25.5 Z" />
        <line x1="19.5" y1="22.8" x2="28.5" y2="22.8" />
      </g>
    </BaseIcon>
  );
}

/** 18. Món bán chạy — Trophy / Top Sellers */
export function TopSellersIcon(props) {
  return (
    <BaseIcon {...props}>
      {/* Cup */}
      <path d="M15.5 10 L32.5 10 L31.5 20.5 C31 25.8 28 29 24 29 C20 29 17 25.8 16.5 20.5 Z" />
      {/* Handles */}
      <path d="M15.8 13 L12.5 13 C10.8 13 9.5 14.3 9.5 16 C9.5 19.5 12 22.5 16.8 23.2" />
      <path d="M32.2 13 L35.5 13 C37.2 13 38.5 14.3 38.5 16 C38.5 19.5 36 22.5 31.2 23.2" />
      {/* Stem & base */}
      <line x1="24" y1="29" x2="24" y2="34.5" />
      <path d="M19.5 34.5 L28.5 34.5 C29.5 34.5 30 35.2 30 36 L30 38.5 L18 38.5 L18 36 C18 35.2 18.5 34.5 19.5 34.5 Z" />
      <line x1="15.5" y1="38.5" x2="32.5" y2="38.5" />
    </BaseIcon>
  );
}

/** 19. Điều hướng — Right Arrow / Chevron */
export function ChevronRightIcon(props) {
  return (
    <BaseIcon {...props}>
      <path d="M18.5 11.5 L30.5 24 L18.5 36.5" />
    </BaseIcon>
  );
}

/** 20. Xu hướng — Trend Up */
export function TrendUpIcon(props) {
  return (
    <BaseIcon {...props}>
      <path d="M8.5 34 L19.5 23 L25.5 28.5 L39 14" />
      <path d="M31 14 L39 14 L39 22" />
    </BaseIcon>
  );
}

/** Optional registry for rendering the full pack dynamically */
// eslint-disable-next-line react-refresh/only-export-components
export const RESTAURANT_ICONS = [
  { id: 1, name: 'RestaurantLogoIcon', vi: 'LOGO NHÀ HÀNG', en: 'Restaurant Logo', Icon: RestaurantLogoIcon },
  { id: 2, name: 'OverviewIcon', vi: 'Tổng quan', en: 'Overview', Icon: OverviewIcon },
  { id: 3, name: 'TableLayoutIcon', vi: 'Sơ đồ bàn', en: 'Table Layout', Icon: TableLayoutIcon },
  { id: 4, name: 'KitchenIcon', vi: 'Bếp', en: 'Kitchen', Icon: KitchenIcon },
  { id: 5, name: 'ReportsIcon', vi: 'Báo cáo', en: 'Reports', Icon: ReportsIcon },
  { id: 6, name: 'TableManagementIcon', vi: 'Quản lý bàn', en: 'Table Management', Icon: TableManagementIcon },
  { id: 7, name: 'MenuIcon', vi: 'Thực đơn', en: 'Menu', Icon: MenuIcon },
  { id: 8, name: 'StaffIcon', vi: 'Nhân viên', en: 'Staff / Employees', Icon: StaffIcon },
  { id: 9, name: 'NotificationsIcon', vi: 'Thông báo', en: 'Notifications', Icon: NotificationsIcon },
  { id: 10, name: 'LogOutIcon', vi: 'Đăng xuất', en: 'Log Out', Icon: LogOutIcon },
  { id: 11, name: 'RefreshIcon', vi: 'Làm mới', en: 'Refresh', Icon: RefreshIcon },
  { id: 12, name: 'RevenueTrendIcon', vi: 'Doanh thu', en: 'Revenue Trend', Icon: RevenueTrendIcon },
  { id: 13, name: 'ReceiptIcon', vi: 'Hóa đơn', en: 'Receipt / Invoices', Icon: ReceiptIcon },
  { id: 14, name: 'ActiveTablesIcon', vi: 'Bàn hoạt động', en: 'Active Tables', Icon: ActiveTablesIcon },
  { id: 15, name: 'DishesOnSaleIcon', vi: 'Món đang bán', en: 'Dishes on Sale', Icon: DishesOnSaleIcon },
  { id: 16, name: 'AreaTableManagementIcon', vi: 'Quản lý khu vực & bàn', en: 'Area & Table Management', Icon: AreaTableManagementIcon },
  { id: 17, name: 'KitchenDisplayIcon', vi: 'Màn hình bếp', en: 'Kitchen Display Screen', Icon: KitchenDisplayIcon },
  { id: 18, name: 'TopSellersIcon', vi: 'Món bán chạy', en: 'Trophy / Top Sellers', Icon: TopSellersIcon },
  { id: 19, name: 'ChevronRightIcon', vi: 'Điều hướng', en: 'Right Arrow / Chevron', Icon: ChevronRightIcon },
  { id: 20, name: 'TrendUpIcon', vi: 'Xu hướng', en: 'Trend Up', Icon: TrendUpIcon },
];