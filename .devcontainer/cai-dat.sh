#!/usr/bin/env bash
# KAN-23: chay mot lan khi tao Codespace - tai thu vien backend va frontend.
set -e
cd "$(dirname "$0")/.."
chmod +x backend/mvnw .devcontainer/*.sh
echo ">> Tai thu vien backend (Maven)..."
(cd backend && ./mvnw -q -DskipTests dependency:go-offline)
echo ">> Tai thu vien frontend (npm)..."
(cd frontend && npm ci --no-audit --no-fund)
echo ">> Cai dat xong."
