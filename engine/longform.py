import sys, os, json, subprocess, re
import numpy as np, cv2
sys.path.insert(0, "/home/claude/gfx")
from audio import *

FPS, W, H = 30, 1920, 1080
O, C = "/home/claude/out/", "/home/claude/cards/"
TMP = os.environ.get("RENDER_DIR", "/home/claude/render/"); os.makedirs(TMP, exist_ok=True)
meta = json.load(open(os.environ.get("VO_META", "/home/claude/tts/long.json")))
INTRO = 5.0  # animated brand intro after the hook


def F(name, w=1.0, focus=None, zoom=0.045, fixed=None):
    return dict(path=name, w=w, focus=focus or (W / 2, H / 2), zoom=zoom, fixed=fixed)

L = lambda n: O + n + ".png"; K = lambda n: C + n + ".png"
SCENES = [  # (visuals, lead seconds before VO, tail seconds after VO)
    ([F(L("L09_false_breakout"), focus=(1450, 820), zoom=0.14)], 0.3, 0.4),
    ([F(K("title")), F(K("fahrplan"), 1.6), F(K("source"))], 0.4, 0.5),
    ([F(K("kap1"), fixed=3.0, zoom=0.03), F(K("supply"), 1.4), F(K("ta_fa"))], 2.5, 0.5),
    ([F(L("L04_range")), F(L("L05_range_trading"), 1.1)], 0, 0.5),
    ([F(K("kap2"), fixed=3.0, zoom=0.03), F(L("L06_volume_compare"), 1.3), F(K("rvol"), 0.8), F(K("leak"), 0.8)], 2.5, 0.5),
    ([F(L("L07_breakout_high_volume"), focus=(1500, 700))], 0, 0.5),
    ([F(L("L08_breakout_low_volume"), focus=(1500, 700))], 0, 0.5),
    ([F(L("L09_false_breakout"), focus=(1500, 750))], 0, 0.5),
    ([F(L("L10_breakdown_high_volume"), focus=(1500, 750))], 0, 0.6),
    ([F(K("kap3"), fixed=3.0, zoom=0.03), F(K("rule"), 0.7), F(L("L11_asymmetry"), 1.3), F(K("noise"), 0.7)], 2.5, 0.5),
    ([F(L("L12_triangle_symmetric"), 1.2), F(L("L13_triangle_ascending"), 1.1), F(L("L14_triangle_descending"), 0.9), F(L("L15_measured_move"))], 0, 0.5),
    ([F(L("L16_market_volume"))], 0, 0.5),
    ([F(K("kap4"), fixed=3.0, zoom=0.03), F(L("L17_checklist"))], 2.5, 0.5),
    ([F(K("errors"))], 0, 0.5),
    ([F(L("L18_ideal_vs_real")), F(K("limits")), F(K("practice"), 0.8)], 0, 0.5),
    ([F(L("L19_quiz"), 2.3, zoom=0.02), F(L("L19_quiz_loesung"), 1.0, zoom=0.02)], 0, 0.5),
    ([F(K("rule")), F(K("endcard"), fixed=20.0, zoom=0.0)], 0, 20.3),
]


def load(path):
    if path == "LOGO":
        img = cv2.imread(C + "blank.png").astype(np.float32)
        lg = cv2.imread(O + "logo_horizontal_transparent_hell.png", cv2.IMREAD_UNCHANGED)
        lg = cv2.resize(lg, (1400, int(1400 * lg.shape[0] / lg.shape[1])), interpolation=cv2.INTER_AREA).astype(np.float32)
        a = lg[:, :, 3:4] / 255; y = (H - lg.shape[0]) // 2
        img[y:y + lg.shape[0], 260:1660] = img[y:y + lg.shape[0], 260:1660] * (1 - a) + lg[:, :, :3] * a
        return img.astype(np.uint8)
    img = cv2.imread(path)
    if img.shape[:2] != (H, W): img = cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)
    return img

wm = cv2.imread(O + "logo_wasserzeichen_150.png", cv2.IMREAD_UNCHANGED)
wm = cv2.resize(wm, (110, 110), interpolation=cv2.INTER_AREA)
wa = (wm[:, :, 3:4].astype(np.float32) / 255 * 0.7); wrgb = wm[:, :, :3].astype(np.float32)
WX, WY = W - 110 - 40, 36


def watermark(fr):
    roi = fr[WY:WY + 110, WX:WX + 110].astype(np.float32)
    fr[WY:WY + 110, WX:WX + 110] = (roi * (1 - wa) + wrgb * wa).astype(np.uint8)


def plan():
    t = INTRO; out = []
    for i, (vis, lead, tail) in enumerate(SCENES):
        dur = lead + meta[i]["dur"] + tail
        fixed = sum(v["fixed"] or 0 for v in vis)
        if vis[-1]["fixed"] and i == len(SCENES) - 1:
            dur = lead + meta[i]["dur"] + 0.5 + vis[-1]["fixed"]
        free = dur - fixed; ws = sum(v["w"] for v in vis if not v["fixed"])
        segs = [(v, v["fixed"] or free * v["w"] / ws) for v in vis]
        out.append(dict(start=t, dur=dur, lead=lead, segs=segs)); t += dur
    return out, t


def frame_of(img, v, lt, d):
    p = min(max(lt / d, 0), 1); p = p * p * (3 - 2 * p)
    s = 1 + v["zoom"] * p; fx, fy = v["focus"]
    if s == 1: return img.copy()
    M = np.float32([[s, 0, (1 - s) * fx], [0, s, (1 - s) * fy]])
    return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_LINEAR)


def render_scene(i, sc):
    out = f"{TMP}scene_{i+1:02d}.mp4"
    if os.path.exists(out): return out
    imgs = [load(v["path"]) for v, _ in sc["segs"]]
    bounds = np.cumsum([0] + [d for _, d in sc["segs"]])
    n = int(round(sc["dur"] * FPS)); XF = 0.45
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out + ".part.mp4"],
                         stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS; k = min(np.searchsorted(bounds, t, side="right") - 1, len(imgs) - 1)
        v, d = sc["segs"][k]; fr = frame_of(imgs[k], v, t - bounds[k], d)
        if k > 0 and t - bounds[k] < XF:  # crossfade from previous image
            pv, pd = sc["segs"][k - 1]; prev = frame_of(imgs[k - 1], pv, t - bounds[k - 1], pd)
            a = (t - bounds[k]) / XF; fr = cv2.addWeighted(prev, 1 - a, fr, a, 0)
        if f < 6:  # quick fade-in from navy at scene start
            fr = cv2.addWeighted(fr, f / 6, np.full_like(fr, (32, 18, 11)), 1 - f / 6, 0)
        if i > 0 and v["path"] not in ("LOGO", K("endcard")): watermark(fr)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); assert p.wait() == 0
    os.rename(out + ".part.mp4", out); return out


def build_audio(scenes, total):
    vo = np.zeros(int((total + 1) * SR), np.float32)
    for i, sc in enumerate(scenes): place(vo, load_vo(meta[i]["file"]), sc["start"] + sc["lead"])
    vo = vo / np.abs(vo).max() * 0.9
    music = pad(total + 1, bar=4.0) * 0.045
    end0 = scenes[-1]["start"] + scenes[-1]["dur"] - 20.0  # endcard: music up
    env = np.ones_like(music); s = int(end0 * SR); r = int(1.5 * SR)
    env[s:s + r] = np.linspace(1, 3.5, r); env[s + r:] = 3.5
    intro = int(3.0 * SR) + int(scenes[1]["start"] * SR)
    a0 = 0; n0 = int(INTRO * SR)
    env[a0:a0 + n0] = 3.5 * np.sin(np.linspace(0, np.pi, n0)) ** 0.5 + 1  # music swell under intro
    music *= env
    e = len(music); f = int(3 * SR); music[e - f:] *= np.linspace(1, 0, f)
    fx = np.zeros_like(vo)
    for i, sc in enumerate(scenes):
        place(fx, sfx("whoosh"), max(sc["start"] - 0.3, 0), 0.8)
        if sc["lead"] >= 2.5: place(fx, sfx("hit"), sc["start"] + 0.1, 0.35)
    place(fx, sfx("hit"), INTRO + 0.4, 0.3)
    i0 = 0.0
    place(fx, sfx("whoosh"), 0.0, 1.0)
    for k in range(6): place(fx, sfx("pop"), i0 + 0.9 + k * 0.18, 0.25 - k * 0.03)  # needle ticks
    place(fx, sfx("hit"), i0 + 2.05, 0.6)  # needle locks in
    place(fx, sfx("whoosh"), i0 + 2.2, 0.7)  # wordmark
    write(TMP + "mix.wav", (vo + music + fx)[:int(total * SR)])


def srt(scenes):
    def ts(x): h = int(x // 3600); m = int(x % 3600 // 60); s = x % 60; return f"{h:02d}:{m:02d}:{int(s):02d},{int((s % 1) * 1000):03d}"
    cues = []
    for i, sc in enumerate(scenes):
        for a, b, s in meta[i]["subs"]:
            a += sc["start"] + sc["lead"]; b += sc["start"] + sc["lead"]
            words = s.split(); chunks = []; cur = []
            for w in words:
                if len(" ".join(cur + [w])) > 80 and cur: chunks.append(cur); cur = [w]
                else: cur.append(w)
            chunks.append(cur); tot = sum(len(" ".join(c)) for c in chunks); t0 = a
            for c in chunks:
                txt = " ".join(c); t1 = t0 + (b - a) * len(txt) / tot
                if len(txt) > 42:  # two lines
                    mid = len(c) // 2; best = min(range(1, len(c)), key=lambda j: abs(len(" ".join(c[:j])) - len(txt) / 2)) if len(c) > 1 else 1
                    txt = " ".join(c[:best]) + "\n" + " ".join(c[best:])
                cues.append((t0, t1, txt)); t0 = t1
    with open(os.environ.get("SRT_OUT", O + "langformat.srt"), "w") as f:
        for n, (a, b, t) in enumerate(cues, 1): f.write(f"{n}\n{ts(a)} --> {ts(b)}\n{t}\n\n")


if __name__ == "__main__":
    scenes, total = plan()
    json.dump([dict(start=s["start"], dur=s["dur"]) for s in scenes], open(TMP + "plan.json", "w"))
    print("total", round(total, 1), [round(s["start"], 1) for s in scenes], flush=True)
    if sys.argv[1] == "stills":
        for i, t in [(0, 10), (1, 1.5), (4, 1.0), (5, 20), (9, 30), (16, 5)]:
            sc = scenes[i]; imgs = [load(v["path"]) for v, _ in sc["segs"]]
            b = np.cumsum([0] + [d for _, d in sc["segs"]]); k = min(np.searchsorted(b, t, side="right") - 1, len(imgs) - 1)
            v, d = sc["segs"][k]; fr = frame_of(imgs[k], v, t - b[k], d)
            if v["path"] not in ("LOGO", K("endcard")): watermark(fr)
            cv2.imwrite(f"/home/claude/frames/lf_{i+1:02d}.jpg", cv2.resize(fr, (640, 360)))
    elif sys.argv[1] == "audio":
        build_audio(scenes, total); srt(scenes)
    else:
        for i, sc in enumerate(scenes):
            render_scene(i, sc); print("scene", i + 1, "done", flush=True)
