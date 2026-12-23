import { useEffect, useState } from 'react'
import { BellOutlined } from '@ant-design/icons'

const dinhDang = (count = 0) => (count > 99 ? '99+' : String(count))

// MicroKit Notification Badge Bell (JS/CSS adaptation): số đếm cuộn khi dữ liệu thật thay đổi.
export default function NotificationBadgeBell({
  count = 0,
  onClick,
  expanded = false,
  nhan = 'Thông báo',
}) {
  const [hien, setHien] = useState({ count: Number(count) || 0, shown: Number(count) || 0, from: -1, tick: 0 })

  useEffect(() => {
    const next = Math.max(0, Number(count) || 0)
    setHien((cur) => {
      if (next === cur.count) return cur
      return { count: next, shown: next, from: cur.shown, tick: cur.tick + 1 }
    })
  }, [count])

  const unread = hien.shown > 0
  const rolling = hien.from >= 0 && dinhDang(hien.from) !== dinhDang(hien.shown)
  const vuaTang = hien.from >= 0 && hien.shown > hien.from

  return (
    <button
      type="button"
      className="badge-bell"
      aria-label={unread ? `${nhan}, ${hien.shown} mục mới` : `${nhan}, không có mục mới`}
      aria-expanded={expanded}
      onClick={onClick}
    >
      <span
        key={hien.tick}
        className="badge-bell__icon"
        data-ring={vuaTang ? 'true' : undefined}
        aria-hidden="true"
      >
        <BellOutlined />
      </span>
      <span className="badge-bell__badge" data-visible={unread ? 'true' : undefined} aria-hidden="true">
        <span key={hien.tick} className="badge-bell__digits">
          {rolling && (
            <span className="badge-bell__digit badge-bell__digit--out">
              {dinhDang(hien.from)}
            </span>
          )}
          <span className="badge-bell__digit" data-roll={rolling ? 'true' : undefined}>
            {dinhDang(hien.shown)}
          </span>
        </span>
      </span>
    </button>
  )
}
