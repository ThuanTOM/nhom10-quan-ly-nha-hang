// MicroKit Complete Spinner Button (JS/CSS adaptation): trạng thái loading/done điều khiển bởi request thật.
export default function CompleteButton({
  children,
  loading = false,
  done = false,
  loadingText = 'Đang xử lý...',
  doneText,
  variant = 'chinh',
  className = '',
  disabled = false,
  type = 'button',
  ...props
}) {
  const state = loading ? 'loading' : done ? 'done' : 'idle'
  return (
    <button
      type={type}
      className={`nut nut-${variant} mk-complete-btn ${className}`.trim()}
      data-state={state}
      aria-busy={loading || undefined}
      disabled={disabled || loading || done}
      {...props}
    >
      <span className="mk-complete-btn__label">
        {state === 'loading' ? loadingText : state === 'done' ? doneText || children : children}
      </span>
      {state === 'loading' && (
        <span className="mk-complete-btn__spinner" aria-hidden="true">
          <svg viewBox="0 0 20 20" fill="none" stroke="currentColor" strokeWidth="2.4">
            <circle cx="10" cy="10" r="8.8" strokeOpacity="0.25" />
            <circle cx="10" cy="10" r="8.8" strokeLinecap="round" strokeDasharray="15.48 55.29" />
          </svg>
        </span>
      )}
      {state === 'done' && (
        <svg
          className="mk-complete-btn__check"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          strokeWidth="2.6"
          strokeLinecap="round"
          strokeLinejoin="round"
          aria-hidden="true"
        >
          <path d="M5 12.5l4.5 4.5L19 7.5" pathLength={1} />
        </svg>
      )}
    </button>
  )
}
