import RevenueWatermark from './RevenueWatermark';
import './RevenueCard.css';

function MiniBowlIcon() {
  return (
    <svg
      className="rev-card__mini-icon"
      viewBox="0 0 48 48"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      aria-hidden="true"
    >
      {/* Đũa / thìa phía sau vành phải */}
      <path
        d="M 33 25 L 40 16"
        stroke="currentColor"
        strokeWidth="3"
        strokeLinecap="round"
      />
      {/* 3 làn khói */}
      <path
        d="M 18 19 C 21 15, 15 11, 18 7"
        stroke="currentColor"
        strokeWidth="2.8"
        strokeLinecap="round"
      />
      <path
        d="M 24 17 C 27 13, 21 9, 24 5"
        stroke="currentColor"
        strokeWidth="2.8"
        strokeLinecap="round"
      />
      <path
        d="M 30 19 C 33 15, 27 11, 30 7"
        stroke="currentColor"
        strokeWidth="2.8"
        strokeLinecap="round"
      />
      {/* Bát & chân đế */}
      <path
        d="M 10 25 L 38 25 C 38 33.5, 33 39.5, 27 41.5 L 21 41.5 C 15 39.5, 10 33.5, 10 25 Z"
        stroke="currentColor"
        strokeWidth="2.9"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
      <path
        d="M 19 41.5 L 29 41.5"
        stroke="currentColor"
        strokeWidth="2.9"
        strokeLinecap="round"
      />
    </svg>
  );
}

export default function RevenueCard({
  title = 'Doanh thu 7 ngày',
  revenue = '183.600 đ',
  dateRange = '16/12/2026 - 22/12/2026',
  trendText = '+12.4%',
  chartData = null,
  isNegative = false,
  showTrend = true,
  className = '',
}) {
  return (
    <section className={`rev-card ${className}`.trim()}>
      {/* Icon nhỏ góc trên phải */}
      <MiniBowlIcon />

      {/* Nội dung KPI bên trái */}
      <div className="rev-card__content">
        <p className="rev-card__title">{title}</p>
        <p className="rev-card__value">{revenue}</p>
        <p className="rev-card__date">{dateRange}</p>
      </div>

      {/* Cụm bát watermark + phần doanh thu xanh lá nằm trước bát */}
      <RevenueWatermark
        className="rev-card__watermark"
        trendText={trendText}
        chartData={chartData}
        isNegative={isNegative}
        showTrend={showTrend}
      />
    </section>
  );
}
