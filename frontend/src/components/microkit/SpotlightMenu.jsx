import { useEffect, useRef } from 'react'

// MicroKit Spotlight Indicator (JS/CSS adaptation): thanh vàng trượt theo mục menu đang chọn.
export default function SpotlightMenu({
  menu,
  activeKey,
  onSelect,
  ariaLabel = 'Điều hướng chính',
}) {
  const navRef = useRef(null)
  const barRef = useRef(null)
  const itemRefs = useRef({})
  const animatedRef = useRef(false)

  useEffect(() => {
    const bar = barRef.current
    const nav = navRef.current
    const button = itemRefs.current[activeKey]
    if (!bar || !nav || !button) {
      if (bar) bar.removeAttribute('data-visible')
      return undefined
    }
    const navRect = nav.getBoundingClientRect()
    const buttonRect = button.getBoundingClientRect()
    bar.style.transition = animatedRef.current
      ? 'top .3s cubic-bezier(.4, 0, .2, 1), height .3s cubic-bezier(.4, 0, .2, 1)'
      : 'none'
    bar.style.top = `${buttonRect.top - navRect.top + nav.scrollTop + 4}px`
    bar.style.height = `${Math.max(0, buttonRect.height - 8)}px`
    bar.setAttribute('data-visible', '')
    const frame = requestAnimationFrame(() => {
      animatedRef.current = true
    })
    return () => cancelAnimationFrame(frame)
  }, [activeKey, menu])

  useEffect(() => {
    const nav = navRef.current
    if (!nav || typeof ResizeObserver === 'undefined') return undefined
    const reposition = () => {
      const bar = barRef.current
      const button = itemRefs.current[activeKey]
      if (!bar || !button) return
      const navRect = nav.getBoundingClientRect()
      const buttonRect = button.getBoundingClientRect()
      bar.style.transition = 'none'
      bar.style.top = `${buttonRect.top - navRect.top + nav.scrollTop + 4}px`
      bar.style.height = `${Math.max(0, buttonRect.height - 8)}px`
      void bar.offsetWidth
      bar.style.transition = ''
    }
    const observer = new ResizeObserver(reposition)
    observer.observe(nav)
    return () => observer.disconnect()
  }, [activeKey])

  const cacNhom = [...new Set(menu.map((m) => m.nhom))]

  return (
    <nav ref={navRef} className="spot-nav" aria-label={ariaLabel}>
      <span ref={barRef} className="spot-bar" aria-hidden="true" />
      {cacNhom.map((nhom) => (
        <div key={nhom} className="spot-group">
          <div className="spot-group__label">{nhom}</div>
          {menu
            .filter((m) => m.nhom === nhom)
            .map((m) => {
              const Icon = m.icon
              const active = activeKey === m.key
              return (
                <button
                  key={m.key}
                  type="button"
                  ref={(el) => {
                    if (el) itemRefs.current[m.key] = el
                    else delete itemRefs.current[m.key]
                  }}
                  className={`spot-item ${active ? 'active' : ''}`.trim()}
                  aria-current={active ? 'page' : undefined}
                  onClick={() => onSelect(m.key)}
                >
                  <span className="spot-item-icon" aria-hidden="true">
                    <Icon />
                  </span>
                  <span>{m.ten}</span>
                </button>
              )
            })}
        </div>
      ))}
    </nav>
  )
}
