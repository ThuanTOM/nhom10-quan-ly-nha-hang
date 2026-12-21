import { CheckCircleFilled, CloseOutlined, ExclamationCircleFilled, InfoCircleFilled } from '@ant-design/icons'

const ICON = {
  success: CheckCircleFilled,
  error: ExclamationCircleFilled,
  info: InfoCircleFilled,
}

// MicroKit Stacking Toasts (JS/CSS adaptation): xếp chồng tối đa 3, tạm dừng khi hover/focus, tự đóng và có nút đóng.
export default function StackingToasts({ toasts, onDismiss, onTamDung }) {
  return (
    <div
      className="toast-stack"
      aria-label="Thông báo"
      aria-live="polite"
      onPointerEnter={(e) => {
        if (e.pointerType === 'mouse') onTamDung(true)
      }}
      onPointerLeave={(e) => {
        if (e.pointerType === 'mouse') onTamDung(false)
      }}
      onFocus={() => onTamDung(true)}
      onBlur={(e) => {
        if (!e.currentTarget.contains(e.relatedTarget)) onTamDung(false)
      }}
      onKeyDown={(e) => {
        if (e.key === 'Escape') onTamDung(false)
      }}
    >
      <div className="toast-stack__ds">
        {toasts.map((t) => {
          const Icon = ICON[t.type] || InfoCircleFilled
          return (
            <div
              key={t.id}
              className="toast-item"
              data-type={t.type}
              data-leaving={t.leaving !== null ? 'true' : undefined}
              role={t.type === 'error' ? 'alert' : 'status'}
            >
              <span className="toast-item__icon" aria-hidden="true">
                <Icon />
              </span>
              <p className="toast-item__title">{t.title}</p>
              <button
                type="button"
                className="toast-item__close"
                aria-label="Đóng thông báo"
                onClick={() => onDismiss(t.id)}
              >
                <CloseOutlined aria-hidden="true" />
              </button>
            </div>
          )
        })}
      </div>
    </div>
  )
}
