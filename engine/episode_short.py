"""Capital Compass – generischer Short-Renderer (1080x1920, 30 fps).

python3 episode_short.py <EP_DIR> text    – vo/short.txt aus SHORT bauen (eine Zeile = ein Beat)
python3 episode_short.py <EP_DIR> render  – /home/claude/vo/<EP>/short.mp3 -> deliver/<EP>/<EP>_Short.mp4 (+ .srt)

script.py:  SHORT = [(sprechtext, headline, visual-notiz), ...]
scenes.py:  optional SHORT_VISUALS(R) -> Liste mit einem Bildpfad pro Beat (quadratisch ideal, z. B. 1080x1080).
            Fehlt sie, wird SHORT_IMAGE(R) (ein Bild) oder das erste Long-Chartbild verwendet.
"""
import sys, os, re, subprocess, importlib.util, math
import numpy as np
import cairocffi as cairo
from collections import namedtuple

EP_DIR = os.path.abspath(sys.argv[1]); STEP = sys.argv[2]; EP = os.path.basename(EP_DIR.rstrip("/"))
sys.path.insert(0, "/home/claude/gfx")
from audio import SR, write, pulse, sfx, place
OUT = "/home/claude/out/"; VO = f"/home/claude/vo/{EP}/short.mp3"; DELIVER = f"/home/claude/deliver/{EP}/"
os.makedirs(DELIVER, exist_ok=True)
W, H, FPS = 1080, 1920, 30
NAVY = (11/255, 18/255, 32/255); GRID = (30/255, 41/255, 59/255); GREEN = (34/255, 197/255, 94/255)
AMBER = (245/255, 183/255, 0); WHITE = (248/255, 250/255, 252/255); MUTED = (148/255, 163/255, 184/255)
TE = namedtuple('TE', 'x_bearing y_bearing width height x_advance y_advance')


def load_mod(name):
    p = os.path.join(EP_DIR, name + ".py")
    spec = importlib.util.spec_from_file_location(f"{EP}_{name}", p); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m


S = load_mod("script"); BEATS = S.SHORT
clean = lambda t: re.sub(r"\s*\[[^\]]{1,20}\]\s*", " ", t).strip()

if STEP == "text":
    os.makedirs(EP_DIR + "/vo", exist_ok=True)
    txt = " ... ".join(clean(b[0]) for b in BEATS)
    open(EP_DIR + "/vo/short.txt", "w").write(txt + "\n"); print(len(txt), "Zeichen:", txt); sys.exit()

# ---------------------------------------------------------------- timing
from episode_long_split import decode, silences, snap, weight  # noqa: E402

a = decode(VO); dur_vo = len(a) / SR; sil = silences(a, 0.12)
s0 = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
s1 = sil[-1][0] if sil and sil[-1][1] > dur_vo - 0.05 else dur_vo
w = np.array([weight(clean(b[0])) for b in BEATS], float); cum = np.r_[0, np.cumsum(w)] / w.sum()
LEAD = 0.25
edges = [s0] + [snap(s0 + c * (s1 - s0), sil, 1.5, False) for c in cum[1:-1]] + [s1]
TOTAL = min(LEAD + s1 + 0.9, 59.5)
beats = [(LEAD + edges[i], LEAD + edges[i + 1], BEATS[i]) for i in range(len(BEATS))]

# ---------------------------------------------------------------- visuals
sc = load_mod("scenes") if os.path.exists(EP_DIR + "/scenes.py") else None
R = lambda n: OUT + n + ".png"
if sc and hasattr(sc, "SHORT_VISUALS"): imgs = sc.SHORT_VISUALS(R)
elif sc and hasattr(sc, "SHORT_IMAGE"): imgs = [sc.SHORT_IMAGE(R)] * len(BEATS)
else: raise SystemExit("scenes.py braucht SHORT_VISUALS(R) oder SHORT_IMAGE(R)")
assert len(imgs) == len(BEATS), "SHORT_VISUALS: genau ein Bild pro Beat"
surf_cache = {}


def surf(p):
    if p not in surf_cache: surf_cache[p] = cairo.ImageSurface.create_from_png(p)
    return surf_cache[p]


WM = surf(OUT + "logo_wasserzeichen_150.png")


def font(c, size, bold=True):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)


def wrap(c, s, size, maxw):
    font(c, size); words = s.split(); lines = []; cur = ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if TE(*c.text_extents(t)).width > maxw and cur: lines.append(cur); cur = wd
        else: cur = t
    lines.append(cur); return lines


def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3


def background():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    c.set_source_rgb(*NAVY); c.paint(); c.set_line_width(1); c.set_source_rgba(*GRID, 0.5)
    for x in range(0, W, 90): c.move_to(x, 0); c.line_to(x, H)
    for y in range(0, H, 90): c.move_to(0, y); c.line_to(W, y)
    c.stroke(); return s


BG = background()
BOX = (45, 600, 990, 990)  # x, y, w, h


def draw_img(c, p, t_local, alpha):
    s = surf(p); iw, ih = s.get_width(), s.get_height(); x, y, bw, bh = BOX
    sc_ = max(bw / iw, bh / ih) * (1.0 + 0.04 * min(t_local / 6, 1))
    c.save(); c.rectangle(x, y, bw, bh); c.clip()
    c.translate(x + bw / 2, y + bh / 2); c.scale(sc_, sc_); c.translate(-iw / 2, -ih / 2)
    c.set_source_surface(s, 0, 0); c.paint_with_alpha(alpha); c.restore()


def frame(t):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_BEST)
    c.set_source_surface(BG, 0, 0); c.paint()
    k = max([i for i, b in enumerate(beats) if b[0] <= t] or [0]); b0, b1, (vo, head, _) = beats[k]
    # Bild mit Überblendung
    if k > 0 and imgs[k] != imgs[k - 1] and t - b0 < 0.35:
        draw_img(c, imgs[k - 1], t - beats[k - 1][0], 1.0); draw_img(c, imgs[k], t - b0, ease((t - b0) / 0.35))
    else:
        j = k
        while j > 0 and imgs[j - 1] == imgs[k]: j -= 1
        draw_img(c, imgs[k], t - beats[j][0], 1.0)
    c.set_source_rgba(*AMBER, 0.9); c.set_line_width(4); c.rectangle(*BOX); c.stroke()
    # Headline oben (pop-in)
    p = ease((t - b0) / 0.25); size = 96
    lines = wrap(c, head, size, 960)
    while len(lines) > 2 and size > 60: size -= 8; lines = wrap(c, head, size, 960)
    y = 330 - (len(lines) - 1) * size * 0.55
    for i, ln in enumerate(lines):
        font(c, size); e = TE(*c.text_extents(ln)); c.save()
        c.translate(W / 2, y + i * size * 1.12); c.scale(0.85 + 0.15 * p, 0.85 + 0.15 * p)
        c.set_source_rgba(*(AMBER if i == len(lines) - 1 else WHITE), p); c.move_to(-e.width / 2 - e.x_bearing, 0); c.show_text(ln); c.restore()
    # Untertitel unten
    sub = clean(vo); lines = wrap(c, sub, 54, 960); y = 1700
    for i, ln in enumerate(lines[:3]):
        font(c, 54); e = TE(*c.text_extents(ln)); x = W / 2 - e.width / 2 - e.x_bearing
        c.set_source_rgba(0, 0, 0, 0.55); c.rectangle(x - 14, y + i * 66 - 50, e.width + 28, 64); c.fill()
        c.set_source_rgb(*WHITE); c.move_to(x, y + i * 66); c.show_text(ln)
    # Wasserzeichen + Fortschritt
    c.save(); c.translate(W - 150, 60); c.scale(0.7, 0.7); c.set_source_surface(WM, 0, 0); c.paint_with_alpha(0.8); c.restore()
    font(c, 30); c.set_source_rgba(*MUTED, 0.9); c.move_to(60, 110); c.show_text("CAPITAL COMPASS")
    c.set_source_rgba(*GRID, 1); c.rectangle(0, H - 14, W, 14); c.fill()
    c.set_source_rgb(*GREEN); c.rectangle(0, H - 14, W * t / TOTAL, 14); c.fill()
    return s


def render():
    tmp = f"/home/claude/render/{EP}_short_video.mp4"
    proc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                             "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
    for n in range(int(TOTAL * FPS)):
        proc.stdin.write(bytes(frame(n / FPS).get_data()))
    proc.stdin.close(); proc.wait()
    # Audio
    vo = np.zeros(int((TOTAL + 1) * SR), np.float32); place(vo, a, LEAD); vo = vo / np.abs(vo).max() * 0.9
    mus = pulse(TOTAL + 1) * 0.06; fx = np.zeros_like(vo)
    for b0, _, _ in beats: place(fx, sfx("whoosh"), max(b0 - 0.15, 0), 0.5)
    mix = (vo + mus + fx)[:int(TOTAL * SR)]; f = int(0.6 * SR); mix[-f:] *= np.linspace(1, 0, f)
    wav = f"/home/claude/render/{EP}_short_mix.wav"; write(wav, mix)
    out = DELIVER + f"{EP}_Short.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", tmp, "-i", wav, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", out], check=True)
    def ts(x): return f"00:00:{int(x):02d},{int((x % 1) * 1000):03d}"
    with open(DELIVER + f"{EP}_Short.srt", "w") as fh:
        for n, (b0, b1, (vo_, _, _)) in enumerate(beats, 1): fh.write(f"{n}\n{ts(b0)} --> {ts(b1)}\n{clean(vo_)}\n\n")
    import cv2
    st = [cv2.resize(cv2.cvtColor(np.frombuffer(bytes(frame((b0 + b1) / 2).get_data()), np.uint8).reshape(H, W, 4), cv2.COLOR_BGRA2BGR), (270, 480)) for b0, b1, _ in beats]
    cv2.imwrite(DELIVER + "Kontrollbild_Short.jpg", np.hstack(st[:8]))
    print(f"fertig: {out}  ({TOTAL:.1f} s, {len(beats)} Beats)")


render()
