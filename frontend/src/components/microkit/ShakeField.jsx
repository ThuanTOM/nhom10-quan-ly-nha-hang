// MicroKit Shake Error Field (JS/CSS adaptation): field group rung khi xác thực thất bại.
export default function ShakeField({ error = false, attempt = 0, className = '', children }) {
  return (
    <div
      className={`shake-field ${error ? 'shake-field--error' : ''} ${className}`.trim()}
      data-shake={error && attempt > 0 ? (attempt % 2 ? 'a' : 'b') : undefined}
    >
      {children}
    </div>
  )
}
