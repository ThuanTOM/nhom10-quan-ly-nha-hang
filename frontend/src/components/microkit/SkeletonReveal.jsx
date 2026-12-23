import { useEffect, useState } from 'react'

export function SkeletonBlock({ width = '100%', height = 16, radius, className = '', style }) {
  return (
    <span
      className={`sk-bone ${className}`.trim()}
      style={{ width, height, borderRadius: radius, ...style }}
    />
  )
}

// MicroKit Skeleton Reveal (JS/CSS adaptation): shimmer khi tải, crossfade sang nội dung thật.
export default function SkeletonReveal({ loading, skeleton, children, className = '' }) {
  const [giuKhung, setGiuKhung] = useState(loading)

  useEffect(() => {
    if (loading) {
      setGiuKhung(true)
      return undefined
    }
    const timer = window.setTimeout(() => setGiuKhung(false), 320)
    return () => window.clearTimeout(timer)
  }, [loading])

  return (
    <div
      className={`sk-reveal ${loading ? 'is-loading' : 'is-loaded'} ${className}`.trim()}
      data-state={loading ? 'loading' : 'loaded'}
      aria-busy={loading || undefined}
    >
      <div className="sk-reveal__content">{loading ? null : children}</div>
      {giuKhung && (
        <div className="sk-reveal__ghost" aria-hidden="true">
          {skeleton}
        </div>
      )}
    </div>
  )
}
