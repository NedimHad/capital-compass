"""Small synth + mixing helpers (48 kHz mono float32)."""
import wave, numpy as np
from scipy.signal import resample_poly, butter, sosfilt

SR = 48000


def load_vo(fn):
    with wave.open(fn) as w:
        a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        sr = w.getframerate()
    return resample_poly(a, SR, sr).astype(np.float32)


def lp(x, f):
    return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x).astype(np.float32)


def hp(x, f):
    return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x).astype(np.float32)


def note(f, dur, kind="pad"):
    t = np.arange(int(dur * SR)) / SR
    if kind == "pad":
        x = sum(np.sin(2 * np.pi * f * d * t + p) for d, p in [(1, 0), (1.004, 1.3), (0.996, 2.1), (2.0, 0.5)])
        x = x / 4
    return x.astype(np.float32)


CHORDS = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [130.81, 196.0, 261.63], [196.0, 246.94, 293.66]]  # Am F C G


def pad(total, bar=4.0, seed=0):
    out = np.zeros(int(total * SR) + SR, np.float32)
    i = 0; pos = 0
    while pos < total:
        ch = CHORDS[i % 4]
        seg = sum(note(f / 2, bar + 1.5) for f in ch) / 3
        n = len(seg); env = np.ones(n, np.float32)
        a, r = int(1.2 * SR), int(1.5 * SR)
        env[:a] = np.linspace(0, 1, a); env[-r:] = np.linspace(1, 0, r)
        s = int(pos * SR); out[s:s + n] += (seg * env)[:len(out) - s]
        pos += bar; i += 1
    out = lp(out, 1400)
    return out[:int(total * SR)] / (np.abs(out).max() + 1e-9)


def pulse(total, bpm=112):
    out = np.zeros(int(total * SR), np.float32)
    beat = 60 / bpm; t = np.arange(int(0.25 * SR)) / SR
    kick = np.sin(2 * np.pi * (50 + 70 * np.exp(-t * 30)) * t) * np.exp(-t * 14)
    rng = np.random.default_rng(1)
    hat = hp(rng.normal(0, 1, int(0.05 * SR)).astype(np.float32), 7000) * np.exp(-np.arange(int(0.05 * SR)) / SR * 80)
    k = 0; pos = 0.0
    while pos < total - 0.3:
        s = int(pos * SR)
        if k % 2 == 0: out[s:s + len(kick)] += kick[:len(out) - s] * 0.9
        else:
            h = s + 0; out[h:h + len(hat)] += hat[:len(out) - h] * 0.25
        pos += beat / 2; k += 1
    return out


def sfx(kind):
    if kind == "pop":
        t = np.arange(int(0.12 * SR)) / SR
        return (np.sin(2 * np.pi * (900 - 400 * t / 0.12) * t) * np.exp(-t * 40)).astype(np.float32) * 0.5
    if kind == "hit":
        t = np.arange(int(0.9 * SR)) / SR
        return (np.sin(2 * np.pi * (40 + 80 * np.exp(-t * 12)) * t) * np.exp(-t * 4)).astype(np.float32)
    if kind == "whoosh":
        n = int(0.6 * SR); rng = np.random.default_rng(3)
        x = rng.normal(0, 1, n).astype(np.float32)
        env = np.sin(np.linspace(0, np.pi, n)) ** 2
        return lp(hp(x, 600), 5000) * env * 0.25
    raise ValueError(kind)


def place(buf, clip, t, gain=1.0):
    s = int(t * SR); e = min(len(buf), s + len(clip))
    if s < len(buf): buf[s:e] += clip[:e - s] * gain


def write(fn, x):
    x = np.clip(x, -1, 1)
    with wave.open(fn, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
