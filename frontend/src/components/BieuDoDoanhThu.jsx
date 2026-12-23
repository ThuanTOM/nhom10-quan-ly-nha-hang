import { useEffect, useId, useRef, useState } from 'react'

const CAO = 248
const LE = { trai: 64, phai: 16, tren: 16, duoi: 32 }

// Biểu đồ vùng doanh thu: đường cam-gold, gradient cam nhạt, lưới mảnh theo Dark Gold.
export default function BieuDoDoanhThu({
  duLieu = [],
  nhanTruc,
  nhanGiaTri,
  dinhDangChiTiet,
  moTa,
  className = '',
}) {
  const gradId = `bieu-do-${useId().replace(/:/g, '')}`
  const wrapRef = useRef(null)
  const [rong, setRong] = useState(720)
  const [chiMuc, setChiMuc] = useState(null)

  useEffect(() => {
    const node = wrapRef.current
    if (!node || typeof ResizeObserver === 'undefined') return undefined
    const capNhat = () => {
      const w = Math.round(node.getBoundingClientRect().width) || 720
      setRong(Math.max(280, w))
    }
    capNhat()
    const observer = new ResizeObserver(capNhat)
    observer.observe(node)
    return () => observer.disconnect()
  }, [])

  if (duLieu.length === 0) return null

  const n = duLieu.length
  const giaTri = duLieu.map((d) => Math.max(0, Number(d.doanhThu) || 0))
  const giaTriMax = Math.max(0, ...giaTri)
  const max = giaTriMax || 1
  const rongVe = Math.max(120, rong - LE.trai - LE.phai)
  const caoVe = CAO - LE.tren - LE.duoi
  const x = (i) => (n === 1 ? LE.trai + rongVe / 2 : LE.trai + (i / (n - 1)) * rongVe)
  const y = (v) => LE.tren + caoVe - (v / max) * caoVe
  const diem = giaTri.map((v, i) => [x(i), y(v)])

  let duong = `M ${diem[0][0]} ${diem[0][1]}`
  for (let i = 1; i < n; i++) {
    const [x0, y0] = diem[i - 1]
    const [x1, y1] = diem[i]
    const dx = (x1 - x0) / 3
    duong += ` C ${x0 + dx} ${y0}, ${x1 - dx} ${y1}, ${x1} ${y1}`
  }
  const day = LE.tren + caoVe
  const vung = `${duong} L ${diem[n - 1][0]} ${day} L ${diem[0][0]} ${day} Z`
  const nhip = n > 1 ? rongVe / (n - 1) : rongVe
  const moc = [1, 0.5, 0]
  const nhieuCot = n > 14
  const diemHover = chiMuc !== null ? diem[chiMuc] : null
  const chiTiet = chiMuc !== null && dinhDangChiTiet ? String(dinhDangChiTiet(duLieu[chiMuc])) : ''
  const tach = chiTiet.indexOf(': ')
  const nhanNgay = tach >= 0 ? chiTiet.slice(0, tach) : ''
  const nhanGia = tach >= 0 ? chiTiet.slice(tach + 2) : chiTiet

  return (
    <div
      ref={wrapRef}
      className={`bieu-do-wrap ${className}`.trim()}
      onMouseLeave={() => setChiMuc(null)}
    >
      <svg
        className="bieu-do-svg"
        width="100%"
        height={CAO}
        viewBox={`0 0 ${rong} ${CAO}`}
        role="img"
        aria-label={moTa}
      >
        <defs>
          <linearGradient id={gradId} x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" className="bieu-do-gradient__dau" />
            <stop offset="100%" className="bieu-do-gradient__cuoi" />
          </linearGradient>
        </defs>

        {moc.map((m) => {
          const yMoc = y(max * m)
          const nhan = m === 0 || giaTriMax === 0 ? (m === 0 ? '0' : '') : nhanGiaTri(giaTriMax * m) || '0'
          return (
            <g key={m}>
              <line className="bieu-do-luoi" x1={LE.trai} y1={yMoc} x2={rong - LE.phai} y2={yMoc} />
              {nhan && (
                <text x={LE.trai - 8} y={yMoc + 3} textAnchor="end">
                  {nhan}
                </text>
              )}
            </g>
          )
        })}

        <path d={vung} fill={`url(#${gradId})`} />
        <path d={duong} className="bieu-do-duong" vectorEffect="non-scaling-stroke" />

        {diemHover && (
          <g pointerEvents="none" aria-hidden="true">
            <line className="bieu-do-truc" x1={diemHover[0]} y1={LE.tren} x2={diemHover[0]} y2={day} />
            <circle className="bieu-do-cham" cx={diemHover[0]} cy={diemHover[1]} r="5" />
          </g>
        )}

        {diem.map(([px, py], i) => {
          const hienNhan = !nhieuCot || i === 0 || i === n - 1 || (n - 1 - i) % 5 === 0
          const cuoi = i === n - 1
          const batDau = Math.max(LE.trai, px - nhip / 2)
          const ketThuc = Math.min(rong - LE.phai, px + nhip / 2)
          return (
            <g key={duLieu[i].ngay ?? i}>
              {(n <= 14 || cuoi) && (
                <circle
                  className={`bieu-do-diem ${cuoi ? 'bieu-do-diem--cuoi' : 'bieu-do-diem--thuong'}`}
                  cx={px}
                  cy={py}
                  r={cuoi ? 4 : 2.5}
                  strokeWidth={cuoi ? 2 : 1.5}
                  vectorEffect="non-scaling-stroke"
                />
              )}
              {hienNhan && (
                <text x={px} y={CAO - 8} textAnchor="middle">
                  {nhanTruc(duLieu[i])}
                </text>
              )}
              <rect
                x={batDau}
                y={LE.tren}
                width={Math.max(0, ketThuc - batDau)}
                height={caoVe}
                fill="transparent"
                onMouseEnter={() => setChiMuc(i)}
              >
                <title>{dinhDangChiTiet(duLieu[i])}</title>
              </rect>
            </g>
          )
        })}
      </svg>

      {diemHover && chiTiet && (
        <div
          className="bieu-do-tooltip"
          aria-hidden="true"
          style={{
            left: `${Math.min(Math.max(diemHover[0], 80), Math.max(80, rong - 80))}px`,
            top: `${Math.max(diemHover[1], 52)}px`,
          }}
        >
          {nhanNgay && <span className="bieu-do-tooltip__ngay">{nhanNgay}</span>}
          {nhanGia && <span className="bieu-do-tooltip__gia">{nhanGia}</span>}
        </div>
      )}
    </div>
  )
}
