"""Gemeinsame Audio-Helfer (Pausenerkennung, Satz-Snapping)."""
import re, subprocess
import numpy as np
import sys; sys.path.insert(0, "/home/claude/gfx")
from audio import SR


def weight(s):  # Sprechdauer-Proxy
    return len(s.replace("...", "")) + 14 * s.count("...") + 5 * len(re.findall(r"[.!?:]", s))


def decode(fn):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", fn, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def silences(a, min_len=0.18):
    hop = int(0.01 * SR); n = len(a) // hop
    rms = np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)
    db = 20 * np.log10(rms + 1e-9); thr = np.percentile(db, 95) - 38
    quiet = db < thr; out = []; i = 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]: j += 1
            if (j - i) * 0.01 >= min_len: out.append((i * 0.01, j * 0.01))
            i = j
        else: i += 1
    return out


def snap(est, sil, win, prefer_long=True):
    cand = [(a, b) for a, b in sil if abs((a + b) / 2 - est) <= win]
    if not cand: return est
    key = (lambda x: (x[1] - x[0]) - 0.08 * abs((x[0] + x[1]) / 2 - est)) if prefer_long else (lambda x: -abs((x[0] + x[1]) / 2 - est))
    a, b = max(cand, key=key); return (a + b) / 2


def sentences(par):
    res = []
    for chunk in par.split("..."):
        for p in re.split(r"(?<=[.!?])\s+", chunk.strip()):
            if p.strip(): res.append(p.strip())
    return res


