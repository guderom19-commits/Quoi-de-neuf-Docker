#!/bin/sh
set -eu

TEMPLATE="/usr/share/nginx/html/index.html.template"
OUT="/usr/share/nginx/html/index.html"

: "${BACKEND_URL:=http://localhost}"
: "${BACKEND_PORT:=5000}"

envsubst '${BACKEND_URL} ${BACKEND_PORT}' < "$TEMPLATE" > "$OUT"
