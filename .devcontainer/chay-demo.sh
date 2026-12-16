#!/usr/bin/env bash
# KAN-23: khoi dong backend (8080) va frontend (5173) chay nen.
# Chay lai bat ky luc nao: bash .devcontainer/chay-demo.sh   (xem log: tail -f /tmp/backend.log)
cd "$(dirname "$0")/.."

# Tren Codespaces, VNPay phai tra khach ve dia chi cong khai cua cong 5173.
if [ -n "$CODESPACE_NAME" ] && [ -z "$VNPAY_RETURN_URL" ]; then
  export VNPAY_RETURN_URL="https://${CODESPACE_NAME}-5173.${GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN:-app.github.dev}/vnpay-ket-qua"
fi

# KAN-25: cho MySQL (container db) san sang truoc khi bat backend.
if [ "$SPRING_PROFILES_ACTIVE" = "mysql" ]; then
  echo "Cho MySQL khoi dong..."
  for i in $(seq 1 60); do
    (echo > /dev/tcp/${DB_HOST:-127.0.0.1}/${DB_PORT:-3306}) 2>/dev/null && { echo "MySQL da san sang."; break; }
    sleep 2
  done
fi

pkill -f "spring-boot:run" 2>/dev/null
pkill -f "vite" 2>/dev/null
sleep 1

(cd backend && setsid nohup ./mvnw -q spring-boot:run > /tmp/backend.log 2>&1 &)
(cd frontend && setsid nohup npm run dev -- --host > /tmp/frontend.log 2>&1 &)

echo "Dang khoi dong backend (8080) va frontend (5173)..."
for i in $(seq 1 90); do
  if curl -s -o /dev/null http://localhost:8080/api/health; then
    echo "Backend da san sang."
    break
  fi
  sleep 2
done
curl -s -o /dev/null http://localhost:8080/api/health || echo "Backend chua len, xem: tail -n 50 /tmp/backend.log"
echo "Mo tab PORTS, bam vao dia chi cua cong 5173 de vao trang dang nhap (tai khoan mau: quanly / 123456)."
[ -n "$VNPAY_RETURN_URL" ] && echo "VNPay Return URL: $VNPAY_RETURN_URL"
exit 0
