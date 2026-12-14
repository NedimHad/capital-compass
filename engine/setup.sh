#!/bin/bash
# Einmal pro Lauf: Engine + Marken-Assets an die festen Arbeitspfade kopieren.
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"
mkdir -p /home/claude/{gfx,out,cards,cards_ep,vo,tts,deliver,render}
cp "$R"/engine/*.py /home/claude/gfx/
cp "$R"/assets/brand/* /home/claude/out/
cp "$R"/assets/cards/* /home/claude/cards/
pip install -q --break-system-packages cairocffi >/dev/null 2>&1 || true
fc-list | grep -qi "Inter" || echo "WARN: Schrift Inter fehlt – Ersatzschrift wird genutzt"
echo "setup ok"
