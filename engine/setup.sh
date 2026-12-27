#!/usr/bin/env bash
# One-time setup of the Leoveda video engine in a fresh container.
set -e
cd "$(dirname "$0")"
npm ci --no-audit --no-fund || npm install --no-audit --no-fund
pip install -q edge-tts 2>/dev/null || pip install -q --break-system-packages edge-tts
# edge-tts reads certifi's bundle; add the session proxy CA if one exists
python3 - <<'PY'
import certifi, pathlib
c = pathlib.Path(certifi.where()); ca = pathlib.Path("/root/.ccr/ca-bundle.crt")
if ca.exists() and "CCR-PROXY-CA" not in c.read_text():
    c.open("a").write("\n# CCR-PROXY-CA\n" + ca.read_text())
PY
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
echo "engine ready"
