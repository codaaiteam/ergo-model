#!/usr/bin/env bash
# Minimal Amazon Ergo request. Works with any OpenAI-compatible provider:
# change BASE_URL, MODEL and the key.
#   Ergo Model:  BASE_URL=https://ergomodel.net/api/v1   MODEL=ergo-1.0
#   OpenRouter:  BASE_URL=https://openrouter.ai/api/v1   MODEL=amazon/ergo-1.0
set -euo pipefail

BASE_URL="${BASE_URL:-https://ergomodel.net/api/v1}"
MODEL="${MODEL:-ergo-1.0}"

curl -sS "$BASE_URL/chat/completions" \
  -H "Authorization: Bearer ${ERGO_API_KEY:?set ERGO_API_KEY}" \
  -H "Content-Type: application/json" \
  -d "{
    \"model\": \"$MODEL\",
    \"max_tokens\": 2048,
    \"reasoning\": {\"effort\": \"low\"},
    \"messages\": [{\"role\": \"user\", \"content\": \"Write a haiku about a very long context window.\"}]
  }"
