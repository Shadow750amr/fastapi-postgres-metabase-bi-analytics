#!/usr/bin/env bash
set -euo pipefail

URL="${API_URL:-http://127.0.0.1:8000/users}"
ID_UNICO="$(date +%s)_$((RANDOM % 9000 + 1000))"
TIMESTAMP_ISO="$(date -u +"%Y-%m-%dT%H:%M:%SZ")"

PAYLOAD=$(cat <<EOF
{
  "name": "user_${ID_UNICO}",
  "email": "user_${ID_UNICO}",
  "password": "user_${ID_UNICO}"
}
EOF
)

RESPUESTA=$(curl -sS -w "\n%{http_code}" \
  -X POST "${URL}" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json" \
  -d "${PAYLOAD}")

HTTP_CODE=$(echo "${RESPUESTA}" | tail -n1)
BODY=$(echo "${RESPUESTA}" | sed '$d')

echo "[${TIMESTAMP_ISO}] HTTP ${HTTP_CODE} -> ${BODY}"