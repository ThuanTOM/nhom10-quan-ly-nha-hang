import { useEffect, useRef, useState } from 'react'

const MAC_DINH = (so) => new Intl.NumberFormat('vi-VN').format(Math.round(so))

// MicroKit Count Up Number (JS/CSS adaptation): số hiển thị chạy tới giá trị thật,
// còn text gốc luôn là giá trị chính xác để screen reader và copy nhận đúng.
export default function CountUpNumber({
  value = 0,
  duration = 1200,
  format = MAC_DINH,
  className = '',
}) {
  const ref = useRef(null)
  const shown = useRef(0)
  const [display, setDisplay] = useState(0)
  const [inView, setInView] = useState(false)
  const so = Number(value) || 0

  useEffect(() => {
    const node = ref.current
    if (!node) return undefined
    if (typeof IntersectionObserver === 'undefined') {
      setInView(true)
      return undefined
    }
    const observer = new IntersectionObserver(
      ([entry]) => {
        if (entry.intersectionRatio < 0.3) return
        observer.disconnect()
        setInView(true)
      },
      { threshold: 0.3 },
    )
    observer.observe(node)
    return () => observer.disconnect()
  }, [])

  useEffect(() => {
    if (!inView) return undefined
    const from = shown.current
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches
    const length = reduce ? 0 : duration
    if (length <= 0) {
      shown.current = so
      setDisplay(so)
      return undefined
    }
    const start = performance.now()
    let frame = 0
    const step = () => {
      const progress = Math.min(1, (performance.now() - start) / length)
      const eased = progress === 1 ? 1 : 1 - Math.pow(2, -10 * progress)
      shown.current = from + (so - from) * eased
      setDisplay(shown.current)
      if (progress < 1) frame = requestAnimationFrame(step)
      else {
        shown.current = so
        setDisplay(so)
      }
    }
    frame = requestAnimationFrame(step)
    return () => cancelAnimationFrame(frame)
  }, [inView, so, duration])

  return (
    <span ref={ref} className={`count-up ${className}`.trim()} title={format(so)}>
      <span className="count-up__value">{format(so)}</span>
      <span className="count-up__ticker" aria-hidden="true">
        {format(display)}
      </span>
    </span>
  )
}
