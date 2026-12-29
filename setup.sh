#!/usr/bin/env bash
set -euo pipefail

echo "=== Fútbol 7 Video Studio — Setup ==="

# 1. FFmpeg
if ! command -v ffmpeg >/dev/null 2>&1; then
  echo "[1/4] Installing FFmpeg..."
  sudo apt-get update && sudo apt-get install -y ffmpeg
else
  echo "[1/4] FFmpeg OK: $(ffmpeg -version | head -n 1)"
fi

# 2. Node.js + HyperFrames
if ! command -v node >/dev/null 2>&1; then
  echo "ERROR: Node.js 20+ is required for HyperFrames." >&2
  exit 1
fi
echo "[2/4] Node OK: $(node -v) — verifying HyperFrames CLI..."
npx --yes hyperframes --version || true

# 3. Python deps: Edge TTS, Faster-Whisper, Pillow
echo "[3/4] Installing Python tools (edge-tts, faster-whisper, pillow)..."
python3 -m pip install --quiet --upgrade edge-tts faster-whisper pillow

# 4. Copy starter team config if missing
if [ ! -f config/team.json ]; then
  cp config/team.example.json config/team.json
  echo "[4/4] Created config/team.json from config/team.example.json — edit it with your club details!"
else
  echo "[4/4] config/team.json already exists."
fi

echo ""
echo "Ready! Run: python3 scripts/apply_team_config.py --template 01-pizarra-tactica --slug 01-mi-episodio"
