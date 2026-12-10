// Goi API backend: tu gan token, tu doi JSON, nem loi kem thong bao tieng Viet.
const KHOA_TOKEN = 'nhahang_token'

export function layToken() {
  try {
    return localStorage.getItem(KHOA_TOKEN)
  } catch {
    return null
  }
}

export function luuToken(token) {
  try {
    if (token) localStorage.setItem(KHOA_TOKEN, token)
    else localStorage.removeItem(KHOA_TOKEN)
  } catch {
    /* trinh duyet chan localStorage: bo qua */
  }
}

export async function goiApi(duongDan, { method = 'GET', body } = {}) {
  const headers = { 'Content-Type': 'application/json' }
  const token = layToken()
  if (token) headers.Authorization = `Bearer ${token}`
  const res = await fetch(`/api${duongDan}`, {
    method,
    headers,
    body: body === undefined ? undefined : JSON.stringify(body),
  })
  const text = await res.text()
  const data = text ? JSON.parse(text) : null
  if (!res.ok) {
    const loi = new Error(data?.loi || `Lỗi ${res.status}`)
    loi.status = res.status
    throw loi
  }
  return data
}

export const dinhDangTien = (so) =>
  new Intl.NumberFormat('vi-VN').format(Number(so || 0)) + ' đ'
