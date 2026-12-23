import { useEffect, useRef, useState } from 'react'

const EASE = 'cubic-bezier(.22, 1, .36, 1)'

// Callback ref: mỗi chữ số mới mount sẽ chạy hiệu ứng cuộn vào/ra.
const roll = (node) => {
  if (!node || typeof node.animate !== 'function') return
  node.getAnimations().forEach((animation) => animation.cancel())
  const direction = Number(node.dataset.direction)
  const leaving = node.dataset.roll === 'out'
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  const away = `translateY(${direction * -100}%)`
  const toward = `translateY(${direction * 100}%)`
  node.animate(
    leaving
      ? [{ transform: 'none', opacity: 1 }, { transform: away, opacity: 0 }]
      : [{ transform: toward, opacity: 0 }, { transform: 'none', opacity: 1 }],
    { duration: reduce ? 0 : 450, easing: EASE, fill: leaving ? 'forwards' : 'none' },
  )
}

// Cột chữ số mới xuất hiện/biến mất tự mở/đóng để số luôn căn giữa.
const resize = (node) => {
  if (!node || typeof node.animate !== 'function') return
  node.getAnimations().forEach((animation) => animation.cancel())
  const width = `${node.offsetWidth}px`
  const leaving = node.dataset.column === 'out'
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  node.animate(leaving ? [{ width }, { width: '0px' }] : [{ width: '0px' }, { width }], {
    duration: reduce ? 0 : 450,
    easing: EASE,
    fill: leaving ? 'forwards' : 'none',
  })
}

function RollingDigits({ value, previous, direction, tick }) {
  const now = String(value)
  const was = String(previous)
  const length = Math.max(now.length, was.length)

  return (
    <span className="rolling-stepper__digits" aria-hidden="true">
      {Array.from({ length }, (_, index) => {
        const place = length - 1 - index
        const digit = now[now.length - 1 - place]
        const old = was[was.length - 1 - place]
        if (digit === old) {
          return (
            <span key={place} className="rolling-stepper__column">
              <span className="rolling-stepper__digit">{digit}</span>
            </span>
          )
        }
        const column = digit === undefined ? 'out' : old === undefined ? 'in' : undefined
        return (
          <span
            key={`${place}-${tick}`}
            ref={column ? resize : undefined}
            className="rolling-stepper__column"
            data-column={column}
          >
            {old !== undefined && (
              <span
                ref={roll}
                className="rolling-stepper__digit"
                data-roll="out"
                data-direction={direction}
              >
                {old}
              </span>
            )}
            {digit !== undefined && (
              <span
                ref={roll}
                className="rolling-stepper__digit"
                data-roll="in"
                data-direction={direction}
              >
                {digit}
              </span>
            )}
          </span>
        )
      })}
    </span>
  )
}

// MicroKit Rolling Number Stepper (JS/CSS adaptation): stepper có kiểm soát, số cuộn theo từng bước.
export default function RollingNumberStepper({
  value,
  onChange,
  min = 1,
  max = 50,
  label = 'Số lượng',
  srLabel = 'Số lượng',
}) {
  const num = Math.min(max, Math.max(min, Number(value) || min))
  const valueRef = useRef(num)
  const [change, setChange] = useState({ value: num, previous: num, direction: 1, tick: 0 })

  useEffect(() => {
    const prev = valueRef.current
    valueRef.current = num
    setChange((cur) => {
      if (cur.value === num) return cur
      return {
        value: num,
        previous: cur.value,
        direction: num >= prev ? 1 : -1,
        tick: cur.tick + 1,
      }
    })
  }, [num])

  const nudge = (direction) => {
    const previous = valueRef.current
    const next = Math.min(max, Math.max(min, previous + direction))
    if (next === previous) return
    valueRef.current = next
    setChange((cur) => ({
      value: next,
      previous,
      direction: direction > 0 ? 1 : -1,
      tick: cur.tick + 1,
    }))
    onChange?.(next)
  }

  return (
    <div className="rolling-stepper" role="group" aria-label={srLabel}>
      <button
        type="button"
        className="rolling-stepper__button"
        aria-label={`Giảm ${srLabel.toLowerCase()}`}
        onClick={() => nudge(-1)}
        disabled={change.value <= min}
      >
        <svg
          width="16"
          height="16"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
          strokeLinecap="round"
          aria-hidden="true"
        >
          <path d="M5 12h14" />
        </svg>
      </button>
      <div className="rolling-stepper__readout">
        <span className="rolling-stepper__number">
          <span className="rolling-stepper__sizer" aria-hidden="true">
            {max}
          </span>
          <output className="rolling-stepper__value" aria-live="polite">
            {change.value}
          </output>
          <RollingDigits {...change} />
        </span>
        <span className="rolling-stepper__label">{label}</span>
      </div>
      <button
        type="button"
        className="rolling-stepper__button"
        aria-label={`Tăng ${srLabel.toLowerCase()}`}
        onClick={() => nudge(1)}
        disabled={change.value >= max}
      >
        <svg
          width="16"
          height="16"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          strokeWidth="2"
          strokeLinecap="round"
          aria-hidden="true"
        >
          <path d="M5 12h14M12 5v14" />
        </svg>
      </button>
    </div>
  )
}
