import { useEffect, useLayoutEffect, useRef } from 'react'

// MicroKit Glide Pill Tabs (JS/CSS adaptation): indicator trượt theo tab, hỗ trợ bàn phím và reduced motion.
export default function GlidePillTabs({
  options = [],
  value,
  onChange,
  ariaLabel = 'Bộ lọc',
  idPrefix,
  panelId,
  className = '',
}) {
  const trackRef = useRef(null)
  const indicatorRef = useRef(null)
  const glideRef = useRef(null)
  const placedRef = useRef(false)

  const timTab = (key) => {
    const track = trackRef.current
    if (!track) return null
    return (
      Array.from(track.querySelectorAll('[data-pill-tab]')).find(
        (el) => el.getAttribute('data-key') === key,
      ) || null
    )
  }

  useLayoutEffect(() => {
    const track = trackRef.current
    const indicator = indicatorRef.current
    if (!track || !indicator) return undefined

    const place = (animate) => {
      const tab = timTab(value)
      if (!tab) {
        indicator.removeAttribute('data-visible')
        return
      }
      if (!animate) indicator.style.transition = 'none'
      indicator.style.transform = `translateX(${tab.offsetLeft}px)`
      indicator.style.width = `${tab.offsetWidth}px`
      indicator.setAttribute('data-visible', '')
      if (!animate) {
        void indicator.offsetWidth
        indicator.style.transition = ''
      }
      const left = tab.offsetLeft - 24
      const right = tab.offsetLeft + tab.offsetWidth + 24
      if (left < track.scrollLeft) track.scrollTo({ left, behavior: animate ? 'smooth' : 'auto' })
      else if (right > track.scrollLeft + track.clientWidth) {
        track.scrollTo({ left: right - track.clientWidth, behavior: animate ? 'smooth' : 'auto' })
      }
    }

    place(placedRef.current)
    placedRef.current = true

    if (typeof ResizeObserver === 'undefined') return undefined
    let lastWidth = track.getBoundingClientRect().width
    const observer = new ResizeObserver(() => {
      const width = track.getBoundingClientRect().width
      if (Math.abs(width - lastWidth) < 0.5) return
      lastWidth = width
      place(false)
    })
    observer.observe(track)
    return () => observer.disconnect()
  }, [value, options])

  useEffect(() => {
    const track = trackRef.current
    const glide = glideRef.current
    if (!track || !glide) return undefined

    const controller = new AbortController()
    const { signal } = controller
    let shown = false

    const place = (tab) => {
      const bounds = track.getBoundingClientRect()
      const rect = tab.getBoundingClientRect()
      const x = rect.left - bounds.left + track.scrollLeft - track.clientLeft
      const y = rect.top - bounds.top + track.scrollTop - track.clientTop
      if (!shown) glide.style.transition = 'opacity 180ms ease'
      glide.style.transform = `translate(${x}px, ${y}px)`
      glide.style.width = `${rect.width}px`
      glide.style.height = `${rect.height}px`
      if (!shown) {
        void glide.offsetWidth
        glide.style.transition = ''
        shown = true
      }
      glide.setAttribute('data-visible', '')
    }

    const hide = () => {
      shown = false
      glide.removeAttribute('data-visible')
    }

    for (const type of ['pointerover', 'focusin']) {
      track.addEventListener(
        type,
        (event) => {
          const tab =
            event.target instanceof Element
              ? event.target.closest('[data-pill-tab]')
              : null
          if (tab && track.contains(tab)) place(tab)
        },
        { signal },
      )
    }
    track.addEventListener('pointerleave', hide, { signal })
    track.addEventListener(
      'focusout',
      (event) => {
        const inside = event.relatedTarget instanceof Node && track.contains(event.relatedTarget)
        if (!inside && !track.matches(':hover')) hide()
      },
      { signal },
    )
    return () => controller.abort()
  }, [])

  const xuLyPhim = (event, index) => {
    let next = null
    if (event.key === 'ArrowRight') next = (index + 1) % options.length
    else if (event.key === 'ArrowLeft') next = (index - 1 + options.length) % options.length
    else if (event.key === 'Home') next = 0
    else if (event.key === 'End') next = options.length - 1
    if (next === null) return
    event.preventDefault()
    const option = options[next]
    onChange(option.key)
    timTab(option.key)?.focus()
  }

  const coTabDuocChon = options.some((o) => o.key === value)

  return (
    <div
      ref={trackRef}
      className={`glide-pill-tabs ${className}`.trim()}
      role="tablist"
      aria-label={ariaLabel}
    >
      <span ref={glideRef} className="glide-pill-tabs__glide" aria-hidden="true" />
      <span ref={indicatorRef} className="glide-pill-tabs__indicator" aria-hidden="true" />
      {options.map((option, index) => {
        const selected = value === option.key
        return (
          <button
            key={option.key}
            id={idPrefix ? `${idPrefix}-tab-${option.key}` : undefined}
            type="button"
            role="tab"
            className="glide-pill-tab"
            data-pill-tab=""
            data-key={option.key}
            data-selected={selected || undefined}
            aria-selected={selected}
            aria-controls={panelId}
            tabIndex={selected || (!coTabDuocChon && index === 0) ? 0 : -1}
            onClick={() => onChange(option.key)}
            onKeyDown={(event) => xuLyPhim(event, index)}
          >
            <span>{option.label}</span>
            {option.count !== undefined && (
              <span className="glide-pill-tab__count">{option.count}</span>
            )}
          </button>
        )
      })}
    </div>
  )
}
