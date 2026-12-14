"""Capital Compass – generischer Langformat-Renderer.

python3 episode_long.py <EP_DIR> <schritt>
  parts   – Sprechtexte vo/Teil_k.txt aus script.py (LONG) bauen (Teile ≤ 3.800 Zeichen, Szene = Absatz)
  split   – /home/claude/vo/<EP>/Teil_k.mp3 in Szenen-WAVs + Satz-Timings zerlegen
  stills  – Kontrollbilder je Kapitel -> deliver/<EP>/Kontrollbild_Kapitel.jpg
  video   – Szenen rendern
  audio   – Mix (VO + Musik + SFX), SRT, Kapitelmarken
  final   – Intro + Szenen + Mix + Untertitelspur + Kapitel -> deliver/<EP>/<EP>_Long.mp4
  all     – split stills video audio final

EP_DIR enthält:
  script.py  – LONG = [(szene, kapitel|None, sprechtext, visual-notiz, overlay), ...], TITLE_LONG, SHORT, TITLE_SHORT
  scenes.py  – def build(F, R, K, B, weight, clean, LONG): -> [(visuals, lead, tail), ...] (eine Zeile pro LONG-Szene)
"""
import sys, os, json, re, subprocess, importlib.util
import numpy as np

EP_DIR = os.path.abspath(sys.argv[1]); STEP = sys.argv[2]
EP = os.path.basename(EP_DIR.rstrip("/"))
GFX = "/home/claude/gfx"; sys.path.insert(0, GFX)
OUT = "/home/claude/out/"; BRAND_CARDS = "/home/claude/cards/"; EP_CARDS = f"/home/claude/cards_ep/{EP}/"
VO_DIR = f"/home/claude/vo/{EP}/"; DELIVER = f"/home/claude/deliver/{EP}/"
os.environ["RENDER_DIR"] = f"/home/claude/render/{EP}/"
os.environ["VO_META"] = f"/home/claude/tts/{EP}_long.json"
os.environ["SRT_OUT"] = DELIVER + f"{EP}_Long.srt"
for d in (VO_DIR, DELIVER, os.environ["RENDER_DIR"], EP_CARDS, "/home/claude/tts"): os.makedirs(d, exist_ok=True)


def load_mod(name):
    spec = importlib.util.spec_from_file_location(f"{EP}_{name}", os.path.join(EP_DIR, name + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m


S = load_mod("script"); LONG = S.LONG
from audio import SR, write
from episode_long_split import decode, silences, snap, sentences, weight


def clean(t):
    return re.sub(r"\s*\[[^\]]{1,20}\]\s*", " ", t).replace("  ", " ").strip()


# ---------------------------------------------------------------- parts
def parts(limit=3800):
    groups, cur = [], []
    for sc in LONG:
        t = clean(sc[2])
        if cur and sum(len(x) + 2 for x in cur) + len(t) > limit: groups.append(cur); cur = []
        cur.append(t)
    groups.append(cur)
    os.makedirs(EP_DIR + "/vo", exist_ok=True)
    for k, g in enumerate(groups, 1):
        open(f"{EP_DIR}/vo/Teil_{k}.txt", "w").write("\n\n".join(g) + "\n")
        print(f"Teil {k}: {len(g)} Szenen, {sum(len(x) for x in g)} Zeichen")


# ---------------------------------------------------------------- split
def split_audio(a, pars, tag, first_index=0):
    """Zerlegt eine Audiodatei in Absätze (pars). Gibt Liste von {file, dur, subs} zurück."""
    dur = len(a) / SR; sil = silences(a); meta = []
    w = np.array([weight(p) for p in pars], float); cum = np.r_[0, np.cumsum(w)] / w.sum()
    s0 = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    s1 = sil[-1][0] if sil and sil[-1][1] > dur - 0.05 else dur
    bounds = [0.0] + [snap(s0 + c * (s1 - s0), sil, 5.0) for c in cum[1:-1]] + [dur]
    for i, p in enumerate(pars):
        t0, t1 = bounds[i], bounds[i + 1]; seg = a[int(t0 * SR):int(t1 * SR)]
        ssil = [(x - t0, y - t0) for x, y in sil if x >= t0 and y <= t1]
        sp0 = ssil[0][1] if ssil and ssil[0][0] < 0.05 else 0.0
        sp1 = ssil[-1][0] if ssil and ssil[-1][1] > (t1 - t0) - 0.05 else t1 - t0
        cut = max(sp0 - 0.25, 0); seg = seg[int(cut * SR):]; sp0 -= cut; sp1 -= cut
        ssil = [(x - cut, y - cut) for x, y in ssil]
        sents = sentences(p); sw = np.array([weight(s) for s in sents], float); sc = np.r_[0, np.cumsum(sw)] / sw.sum()
        edges = [sp0] + [snap(sp0 + c * (sp1 - sp0), ssil, 1.6, False) for c in sc[1:-1]] + [sp1]
        subs = []
        for j, s in enumerate(sents):
            st, en = edges[j], edges[j + 1]
            for x, y in ssil:
                if abs((x + y) / 2 - en) < 0.02: en = x
                if abs((x + y) / 2 - st) < 0.02: st = y
            subs.append((round(st, 3), round(max(en, st + 0.5), 3), s))
        fn_out = f"/home/claude/tts/{EP}_{tag}_{first_index + i + 1:02d}.wav"; write(fn_out, seg)
        meta.append({"file": fn_out, "dur": len(seg) / SR, "subs": subs})
    return meta


def split():
    meta = []; k = 1
    while os.path.exists(f"{EP_DIR}/vo/Teil_{k}.txt"):
        fn = VO_DIR + f"Teil_{k}.mp3"
        assert os.path.exists(fn), f"fehlt: {fn}"
        pars = [p for p in open(f"{EP_DIR}/vo/Teil_{k}.txt").read().split("\n\n") if p.strip()]
        m = split_audio(decode(fn), pars, "long", len(meta)); meta += m
        for i, x in enumerate(m): print(f"Teil {k} Szene {len(meta) - len(m) + i + 1:2d}  {x['dur']:6.1f}s  {len(x['subs'])} Sätze", flush=True)
        k += 1
    assert len(meta) == len(LONG), (len(meta), len(LONG))
    json.dump(meta, open(os.environ["VO_META"], "w"), ensure_ascii=False, indent=1)


if STEP == "parts": parts(); sys.exit()
if STEP in ("split", "all"):
    split()
    if STEP == "split": sys.exit()

# ---------------------------------------------------------------- render
import longform as LF
from longform import F
LF.C = BRAND_CARDS  # K("endcard") im Renderer = Marken-Endcard (ohne Wasserzeichen)
R = lambda n: OUT + n + ".png"; K = lambda n: EP_CARDS + n + ".png"; B = lambda n: BRAND_CARDS + n + ".png"
LF.SCENES = load_mod("scenes").build(F, R, K, B, weight, clean, LONG)
assert len(LF.SCENES) == len(LONG), "scenes.py muss genau eine Zeile pro LONG-Szene liefern"


def chapters(scenes):
    out = [(0.0, LONG[0][1] or "Intro")]
    for i, sc in enumerate(scenes):
        if i and LONG[i][1]: out.append((sc["start"], LONG[i][1]))
    fmt = lambda x: f"{int(x // 60)}:{int(x % 60):02d}"
    txt = "\n".join(f"{fmt(t)} {n}" for t, n in out)
    open(DELIVER + "Kapitelmarken.txt", "w").write(txt + "\n")
    end = scenes[-1]["start"] + scenes[-1]["dur"]
    with open(LF.TMP + "chapters.ffmeta", "w") as f:
        f.write(";FFMETADATA1\n")
        for (t, n), e in zip(out, [t for t, _ in out[1:]] + [end]):
            f.write(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(t * 1000)}\nEND={int(e * 1000)}\ntitle={n}\n")
    short = [b - a for (a, _), (b, _) in zip(out, out[1:])]
    if short and min(short) < 10: print("WARN: Kapitel kürzer als 10 s – YouTube ignoriert dann alle Kapitel")
    print(txt)


def contact_sheet(scenes):
    import cv2
    tiles = []
    idx = [0] + [i for i in range(1, len(scenes)) if LONG[i][1]]
    for i in idx:
        sc = scenes[i]; t = sc["lead"] + 2.0
        imgs = [LF.load(v["path"]) for v, _ in sc["segs"]]
        b = np.cumsum([0] + [d for _, d in sc["segs"]]); k = min(np.searchsorted(b, t, side="right") - 1, len(imgs) - 1)
        v, d = sc["segs"][k]; fr = LF.frame_of(imgs[k], v, t - b[k], d).copy(); LF.watermark(fr)
        fr = cv2.resize(fr, (640, 360)); cv2.rectangle(fr, (0, 0), (640, 34), (11, 18, 32), -1)
        cv2.putText(fr, (LONG[i][1] or "Intro")[:52], (8, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.62, (0, 183, 245), 2, cv2.LINE_AA)
        tiles.append(fr)
    while len(tiles) % 3: tiles.append(np.zeros_like(tiles[0]))
    rows = [np.hstack(tiles[r:r + 3]) for r in range(0, len(tiles), 3)]
    cv2.imwrite(DELIVER + "Kontrollbild_Kapitel.jpg", np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 82])


scenes, total = LF.plan()
print("Gesamt", round(total, 1), "s", flush=True)
if STEP in ("stills", "all"): contact_sheet(scenes)
if STEP in ("video", "all"):
    for i, sc in enumerate(scenes): LF.render_scene(i, sc); print("Szene", i + 1, "fertig", flush=True)
if STEP in ("audio", "all"):
    LF.build_audio(scenes, total); LF.srt(scenes); chapters(scenes)
if STEP in ("final", "all"):
    T = LF.TMP
    with open(T + "list.txt", "w") as f:
        f.write(f"file '{OUT}intro.mp4'\n")
        for i in range(len(scenes)): f.write(f"file '{T}scene_{i + 1:02d}.mp4'\n")
    out = DELIVER + f"{EP}_Long.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", T + "list.txt",
                    "-i", T + "mix.wav", "-i", os.environ["SRT_OUT"], "-i", T + "chapters.ffmeta",
                    "-map", "0:v", "-map", "1:a", "-map", "2:s", "-map_metadata", "3", "-map_chapters", "3",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-c:s", "mov_text",
                    "-metadata:s:s:0", "language=deu", "-t", f"{total:.3f}", "-movflags", "+faststart", out], check=True)
    print("fertig:", out)
