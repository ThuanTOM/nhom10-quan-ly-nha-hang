const pixelDelays = Array.from({ length: 16 }, (_, index) =>
  Math.hypot(Math.floor(index / 4) - 1.5, (index % 4) - 1.5) * 0.12,
)

// MicroKit Secure Purchase Button (JS/CSS adaptation): trạng thái processing nối trực tiếp với API thanh toán.
export default function SecurePayButton({
  processing = false,
  children,
  processingLabel = 'Đang xử lý...',
  onClick,
  disabled = false,
  type = 'button',
}) {
  return (
    <button
      type={type}
      className="nut nut-chinh secure-pay-btn"
      data-state={processing ? 'processing' : 'idle'}
      aria-busy={processing || undefined}
      disabled={disabled || processing}
      onClick={onClick}
    >
      <span className="secure-pay-btn__glyph" aria-hidden="true">
        <span className="secure-pay-btn__loader">
          {pixelDelays.map((delay, index) => (
            <span
              key={index}
              className="secure-pay-btn__pixel"
              style={{ animationDelay: `${delay}s` }}
            />
          ))}
        </span>
      </span>
      <span className="secure-pay-btn__label" aria-live="polite">
        <span key={processing ? 'processing' : 'idle'} className="secure-pay-btn__label-text">
          {processing ? processingLabel : children}
        </span>
      </span>
    </button>
  )
}
