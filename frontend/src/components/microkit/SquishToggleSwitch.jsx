import { useId, useState } from 'react'

// MicroKit Squish Toggle Switch (JS/CSS adaptation): toggle có role switch, thumb ép khi nhấn.
export default function SquishToggleSwitch({
  checked = false,
  onChange,
  label,
  ariaLabel,
  disabled = false,
  id,
}) {
  const autoId = useId()
  const switchId = id || autoId
  const [pressed, setPressed] = useState(false)

  const toggle = () => {
    if (disabled) return
    onChange?.(!checked)
  }

  return (
    <div className="squish-toggle">
      {label && (
        <label className="squish-toggle__label" htmlFor={switchId}>
          {label}
        </label>
      )}
      <button
        id={switchId}
        type="button"
        role="switch"
        aria-checked={checked}
        aria-label={ariaLabel || (label ? undefined : 'Bật tắt')}
        disabled={disabled}
        className="squish-toggle__switch"
        data-pressed={pressed ? 'true' : undefined}
        onPointerDown={(event) => {
          if (event.button === 0) setPressed(true)
        }}
        onPointerUp={() => setPressed(false)}
        onPointerLeave={() => setPressed(false)}
        onPointerCancel={() => setPressed(false)}
        onBlur={() => setPressed(false)}
        onKeyDown={(event) => {
          if (event.key === ' ' || event.key === 'Enter') setPressed(true)
        }}
        onKeyUp={(event) => {
          if (event.key === ' ' || event.key === 'Enter') setPressed(false)
        }}
        onClick={toggle}
      >
        <span className="squish-toggle__thumb" />
      </button>
    </div>
  )
}
