"""Lädt die ElevenLabs-Takes eines Episoden-Laufs herunter.

python3 fetch_vo.py <EP> <urls.json>
urls.json: {"1": url, "2": url, "3": url, "short": url}   (Keys = Teil-Nummern bzw. "short")
Ziel: /home/claude/vo/<EP>/Teil_k.mp3 bzw. short.mp3
"""
import sys, json, os, subprocess
ep, cfg = sys.argv[1], json.load(open(sys.argv[2]))
d = f"/home/claude/vo/{ep}/"; os.makedirs(d, exist_ok=True)
for k, url in cfg.items():
    fn = d + ("short.mp3" if k == "short" else f"Teil_{k}.mp3")
    r = subprocess.run(["curl", "-sS", "-f", "-o", fn, url], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"Download {k} fehlgeschlagen: {r.stderr.strip()} – bei 403 ist elevenlabsusercontent.com nicht freigegeben.")
    dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", fn],
                         capture_output=True, text=True).stdout.strip()
    print(f"{k}: {fn}  {float(dur):.1f} s")
