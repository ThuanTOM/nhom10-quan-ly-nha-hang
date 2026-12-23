import { useId } from 'react';

// Đường cong mặc định khớp chính xác với ảnh mẫu
const DEFAULT_LINE_PATH =
  'M 68 86 ' +
  'C 80 76, 86 67, 97 68 ' +
  'C 107 69, 111 76, 121 74 ' +
  'C 134 71, 142 47, 155 46 ' +
  'C 167 45, 173 59, 184 58 ' +
  'C 196 57, 206 38, 218 27';

/**
 * Tạo đường cong mượt (cubic Bezier) từ mảng số thật khi truyền prop `chartData`.
 * Trả về { linePath, areaPath } khớp hệ tọa độ viewBox 260x195.
 */
function buildSparklinePaths(values) {
  if (!Array.isArray(values) || values.length < 2) {
    return {
      linePath: DEFAULT_LINE_PATH,
      areaPath: `${DEFAULT_LINE_PATH} L 218 104 L 68 104 Z`,
    };
  }

  const xStart = 68;
  const xEnd = 218;
  const yTop = 27;
  const yBottom = 86;
  const baselineY = 104;

  const numeric = values.map((v) => Number(v) || 0);
  const minVal = Math.min(...numeric);
  const maxVal = Math.max(...numeric);
  const range = maxVal - minVal || 1;
  const stepX = (xEnd - xStart) / (numeric.length - 1);

  const pts = numeric.map((val, idx) => ({
    x: Number((xStart + idx * stepX).toFixed(2)),
    y: Number((yBottom - ((val - minVal) / range) * (yBottom - yTop)).toFixed(2)),
  }));

  let linePath = `M ${pts[0].x} ${pts[0].y}`;
  for (let i = 0; i < pts.length - 1; i += 1) {
    const p0 = pts[i - 1] || pts[i];
    const p1 = pts[i];
    const p2 = pts[i + 1];
    const p3 = pts[i + 2] || p2;

    const cp1x = Number((p1.x + (p2.x - p0.x) / 6).toFixed(2));
    const cp1y = Number((p1.y + (p2.y - p0.y) / 6).toFixed(2));
    const cp2x = Number((p2.x - (p3.x - p1.x) / 6).toFixed(2));
    const cp2y = Number((p2.y - (p3.y - p1.y) / 6).toFixed(2));

    linePath += ` C ${cp1x} ${cp1y}, ${cp2x} ${cp2y}, ${p2.x} ${p2.y}`;
  }

  const last = pts[pts.length - 1];
  const areaPath = `${linePath} L ${last.x} ${baselineY} L ${pts[0].x} ${baselineY} Z`;

  return { linePath, areaPath };
}

export default function RevenueWatermark({
  trendText = '+12.4%',
  chartData = null,
  className = '',
  showTrend = true,
  isNegative = false,
}) {
  // Khử ký tự ":" của React 18 useId() để url(#...) hoạt động ổn định trên mọi trình duyệt
  const rawId = useId();
  const gradientId = `rev-area-${rawId.replace(/[^a-zA-Z0-9_-]/g, '')}`;

  const { linePath, areaPath } = buildSparklinePaths(chartData);
  const accentColor = isNegative ? '#F05B5B' : '#14D18E';
  const lineColor = isNegative ? '#FF6B6B' : '#16DC95';

  return (
    <div className={`rev-watermark ${className}`.trim()} aria-hidden="true">
      {/* LỚP 1 (PHÍA SAU): Bát, đũa và 3 làn khói */}
      <svg
        className="rev-watermark__layer rev-watermark__layer--bowl"
        viewBox="0 0 260 195"
        fill="none"
        xmlns="http://www.w3.org/2000/svg"
      >
        {/* Đũa / thìa cắm phía sau vành phải */}
        <path
          d="M 201 106 L 239 68"
          stroke="#704721"
          strokeWidth="12"
          strokeLinecap="round"
        />

        {/* 3 làn khói S-curve (nằm sau biểu đồ xanh) */}
        <path
          d="M 98 83 C 122 66, 74 48, 96 31"
          stroke="#704721"
          strokeWidth="11"
          strokeLinecap="round"
        />
        <path
          d="M 138 80 C 164 60, 114 39, 138 18"
          stroke="#704721"
          strokeWidth="11"
          strokeLinecap="round"
        />
        <path
          d="M 177 81 C 201 64, 155 46, 175 29"
          stroke="#704721"
          strokeWidth="11"
          strokeLinecap="round"
        />

        {/* Thân bát & chân đế */}
        <path
          d="M 49 111 L 217 111 C 221 111, 223 114, 222 119 C 218 153, 198 178, 170 187 L 170 198 L 96 198 L 96 187 C 68 178, 48 153, 44 119 C 43 114, 45 111, 49 111 Z"
          stroke="#704721"
          strokeWidth="9.5"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
      </svg>

      {/* LỚP 2 (PHÍA TRƯỚC): Biểu đồ doanh thu xanh lá + mũi tên + % */}
      <svg
        className="rev-watermark__layer rev-watermark__layer--revenue"
        viewBox="0 0 260 195"
        fill="none"
        xmlns="http://www.w3.org/2000/svg"
      >
        <defs>
          <linearGradient
            id={gradientId}
            gradientUnits="userSpaceOnUse"
            x1="0"
            y1="27"
            x2="0"
            y2="104"
          >
            <stop offset="0%" stopColor={accentColor} stopOpacity="0.46" />
            <stop offset="55%" stopColor={accentColor} stopOpacity="0.16" />
            <stop offset="100%" stopColor={accentColor} stopOpacity="0" />
          </linearGradient>
        </defs>

        {/* Mảng gradient mờ đè lên trước các làn khói */}
        <path d={areaPath} fill={`url(#${gradientId})`} />

        {/* Đường tăng trưởng xanh lá nằm trên cùng */}
        <path
          className="rev-watermark__line"
          d={linePath}
          stroke={lineColor}
          strokeWidth="5.2"
          strokeLinecap="round"
          strokeLinejoin="round"
        />

        {/* Mũi tên xu hướng & phần trăm bên trong lòng bát */}
        {showTrend && (
          <g className="rev-watermark__trend">
            {isNegative ? (
              <>
                <path
                  d="M 71 134 L 81 143 L 89 136 L 103 149"
                  stroke={accentColor}
                  strokeWidth="4.2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
                <path
                  d="M 94 149 L 103 149 L 103 140"
                  stroke={accentColor}
                  strokeWidth="4.2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              </>
            ) : (
              <>
                <path
                  d="M 71 148 L 81 139 L 89 146 L 103 133"
                  stroke={accentColor}
                  strokeWidth="4.2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
                <path
                  d="M 94 133 L 103 133 L 103 142"
                  stroke={accentColor}
                  strokeWidth="4.2"
                  strokeLinecap="round"
                  strokeLinejoin="round"
                />
              </>
            )}

            <text
              x="115"
              y="150"
              fill={accentColor}
              fontSize="25"
              fontWeight="600"
              fontFamily="'Inter', 'Roboto', system-ui, -apple-system, sans-serif"
              letterSpacing="0.01em"
            >
              {trendText}
            </text>
          </g>
        )}
      </svg>
    </div>
  );
}
