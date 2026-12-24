#!/usr/bin/env bash
# Goi thu he thong dang chay (mac dinh http://localhost:5173): trang web, dang nhap, phan quyen, so do ban.
set -euo pipefail
goc="${1:-http://localhost:5173}"

for i in $(seq 1 60); do
  curl -fs "$goc/api/health" >/dev/null && break
  [ "$i" = 60 ] && { echo "LOI: backend khong len sau 2 phut"; exit 1; }
  sleep 2
done

ma() { curl -s -o /dev/null -w '%{http_code}' "$@"; }
kiem() { [ "$2" = "$3" ] && echo "DAT  $1" || { echo "LOI  $1: mong doi $3, nhan $2"; exit 1; }; }
token() {
  curl -fs -H 'Content-Type: application/json' -H "Origin: $goc" \
    -d "{\"tenDangNhap\":\"$1\",\"matKhau\":\"123456\"}" "$goc/api/auth/login" | sed -E 's/.*"token":"([^"]+)".*/\1/'
}

kiem "Trang chu" "$(ma "$goc/")" 200
kiem "Trang con cua React" "$(ma "$goc/vnpay-ket-qua")" 200
kiem "Chua dang nhap bi chan" "$(ma "$goc/api/so-do-ban")" 401
t="$(token phucvu)"
kiem "Phuc vu xem so do ban" "$(ma -H "Authorization: Bearer $t" "$goc/api/so-do-ban")" 200
kiem "Phuc vu khong xem duoc nhan vien" "$(ma -H "Authorization: Bearer $t" "$goc/api/nhan-vien")" 403
