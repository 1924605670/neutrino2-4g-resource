#!/usr/bin/env bash
set -euo pipefail
HF_ENDPOINT="${HF_ENDPOINT:-https://hf-mirror.com}"
OUT="${OUT:-models/Neutrino-2}"
mkdir -p "$OUT"
if command -v hf >/dev/null 2>&1; then
  hf download FermionResearch/Neutrino-2 --local-dir "$OUT" --endpoint "$HF_ENDPOINT" \
    --include "neutrino-2-server.weights" "tokenizer.json" "config.json" "chat_template.jinja" "WEIGHTS_MANIFEST.json" "LICENSE*" "NOTICE" "README.md"
elif command -v huggingface-cli >/dev/null 2>&1; then
  HF_ENDPOINT="$HF_ENDPOINT" huggingface-cli download FermionResearch/Neutrino-2 --local-dir "$OUT" \
    --include "neutrino-2-server.weights" "tokenizer.json" "config.json" "chat_template.jinja" "WEIGHTS_MANIFEST.json" "LICENSE*" "NOTICE" "README.md"
else
  echo "请先安装: pip install -U 'huggingface_hub[cli]'" >&2
  exit 1
fi
echo "下载完成: $OUT"
