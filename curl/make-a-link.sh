#!/bin/sh
# Make one link for both stores, then test that every destination works.
# Needs GO2MYAPP_KEY (Settings, API keys) and jq.
set -eu
api=https://go2myapp.com/api/v1

link=$(curl -fsS "$api/links" \
  -H "Authorization: Bearer $GO2MYAPP_KEY" -H "Content-Type: application/json" \
  -d '{
    "link_type": "universal",
    "name": "Leeds window",
    "ios_url": "https://apps.apple.com/app/id123456789",
    "android_url": "https://play.google.com/store/apps/details?id=com.example.app",
    "fallback_url": "https://example.com/app",
    "tags": ["spring"]
  }')

id=$(printf '%s' "$link" | jq -r .id)
slug=$(printf '%s' "$link" | jq -r .slug)
echo "Link:    $(printf '%s' "$link" | jq -r .short_url)"
echo "QR code: https://go2myapp.com/qr/$slug.svg"
curl -fsS -X POST "$api/links/$id/test" -H "Authorization: Bearer $GO2MYAPP_KEY" | jq .
