"""Video 2 'Trendwende erkennen' – Grafiken R01–R12 (1920x1080, Brand-Stil aus brand.py)."""
import sys; sys.path.insert(0, "/home/claude/gfx")
from brand import *
import brand as _b
_save = _b.save
def save(fig, name): _save(fig, "E02_" + name)
from matplotlib.patches import RegularPolygon, FancyBboxPatch

N = 90
FOOT = "Capital Compass · @CapitalCompass_DE"


def vol(n, base=10, spikes=(), seed=3):
    rng = np.random.default_rng(seed); v = base + rng.normal(0, 1.6, n)
    for a, b, m in spikes: v[a:b] *= m
    return np.clip(v, 2, None)


def mark(ax, x, y, s, col, dy, size=18, dot=True):
    if dot: ax.scatter([x], [y], s=260, facecolor="none", edgecolor=col, lw=3, zorder=9)
    ax.text(x, y + dy, s, color=col, fontsize=size, weight="bold", ha="center", va="center", zorder=10)


def num(ax, x, y, k, col):
    ax.scatter([x], [y], s=900, color=col, zorder=9)
    ax.text(x, y, str(k), color=BG, fontsize=18, weight="bold", ha="center", va="center", zorder=10)


def ext(cl, a, b, fn):  # index of extreme in [a,b)
    return a + int(fn(cl[a:b]))


def foot(fig, right=FOOT, hypo=True, framed=False):
    if framed:
        if right != FOOT: fig.text(0.5, 0.035, right, fontsize=13, color=MUTED, ha="center")
        return
    if hypo: fig.text(0.06, 0.035, HYPO, fontsize=13, color=MUTED)
    fig.text(0.96, 0.035, right, fontsize=13, color=MUTED, ha="right")


def tag(fig, s, col=AMBER, x=0.94, y=0.80, size=30):
    fig.text(x, y, s, fontsize=size, weight="bold", color=col, ha="right")


# ---------- R01 Hook: langer Trend, Kopf-Schulter, Kippen ----------
HS = [(0, 22), (.30, 48), (.40, 62), (.46, 55), (.54, 74), (.62, 56), (.70, 64), (.78, 52), (.84, 56), (.92, 44), (1, 34)]
cl = path(HS, N, 0.6, 5)
fig, ax, _ = frame("Das Ende eines Trends", "Monatelanger Anstieg – und dann kippt das Bild", vol=False)
candles(ax, cl, 6); ax.set_ylim(12, 86)
for (a, b, s) in [(30, 44, "Linke Schulter"), (44, 60, "Kopf"), (60, 72, "Rechte Schulter")]:
    i = ext(cl, a, b, np.argmax); mark(ax, i, cl[i] + 2.5, s, AMBER, 4.5)
ax.annotate("", xy=(88, 32), xytext=(76, 52), arrowprops=dict(arrowstyle="-|>", color=RED, lw=4, mutation_scale=30), zorder=8)
label(ax, 3, 78, "Hier kaufen die meisten noch …", MUTED, 20)
tag(fig, "TRENDWENDE", RED)
foot(fig, framed=True); save(fig, "R01_hook_trendende.png")

# ---------- R02 Grundprinzip: Zähl bis drei ----------
fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
fig.text(0.06, 0.92, "Wann ein Trend wirklich gilt", fontsize=40, weight="bold")
fig.text(0.06, 0.875, "2 = vorläufig · 3 = bestätigt", fontsize=22, color=AMBER, weight="bold")
specs = [("Aufwärtstrend: steigende Tiefs", [(0, 30), (.12, 42), (.22, 34), (.38, 50), (.50, 41), (.66, 58), (.78, 49), (1, 66)],
          [(.22, np.argmin), (.50, np.argmin), (.78, np.argmin)], GREEN, -4.5),
         ("Abwärtstrend: fallende Hochs", [(0, 68), (.12, 56), (.22, 64), (.38, 48), (.50, 57), (.66, 40), (.78, 49), (1, 32)],
          [(.22, np.argmax), (.50, np.argmax), (.78, np.argmax)], RED, 4.5)]
for i, (lab, pts, ex, col, dy) in enumerate(specs):
    ax = fig.add_axes([0.06 + i * 0.47, 0.14, 0.42, 0.64]); style(ax)
    c = path(pts, 60, 0.35, 20 + i); candles(ax, c, 22 + i, wick=0.5); ax.set_ylim(22, 76)
    ax.set_title(lab, fontsize=24, weight="bold", color=col, loc="left", pad=10)
    xs, ys = [], []
    for k, (t, fn) in enumerate(ex, 1):
        j = ext(c, int(t * 59) - 4, int(t * 59) + 5, fn); y = c[j] + (-1.2 if dy < 0 else 1.2)
        j = j + 0; xs.append(j); ys.append(y + (-1.6 if dy < 0 else 1.6)); num(ax, j, ys[-1], k, col if k == 3 else MUTED)
    ax.plot(xs, ys, color=col, lw=2.5, ls="--", zorder=5)
    ax.text(xs[1], ys[1] + dy * 1.1, "vorläufig", color=MUTED, fontsize=17, ha="center", va="center", weight="bold")
    ax.text(xs[2], ys[2] + dy * 1.1, "bestätigt", color=col, fontsize=17, ha="center", va="center", weight="bold")
foot(fig, "Basis: Pistolese"); save(fig, "R02_grundprinzip_drei.png")

# ---------- R03 Kopf-Schulter: klassisch + asymmetrisch ----------
fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
fig.text(0.06, 0.92, "Kopf-Schulter-Formation", fontsize=40, weight="bold")
fig.text(0.06, 0.875, "Signal laut Buch: bestätigter Abwärtstrend ab der rechten Schulter", fontsize=20, color=MUTED)
P1 = [(0, 30), (.18, 52), (.26, 44), (.42, 66), (.54, 46), (.66, 54), (.72, 47), (.78, 51), (.84, 42), (.90, 46), (1, 30)]
P2 = [(0, 30), (.12, 50), (.18, 44), (.28, 54), (.34, 45), (.48, 66), (.60, 45), (.72, 50), (.80, 41), (.86, 44), (1, 28)]
for i, (pts, lab, shoulders) in enumerate([
        (P1, "Lehrbuch: links · Kopf · rechts", [((.10, .24), "L"), ((.34, .50), "Kopf"), ((.58, .70), "R")]),
        (P2, "Real: asymmetrisch, zwei linke Schultern", [((.06, .16), "L1"), ((.22, .32), "L2"), ((.40, .56), "Kopf"), ((.64, .76), "R")])]):
    ax = fig.add_axes([0.06 + i * 0.47, 0.14, 0.42, 0.64]); style(ax)
    c = path(pts, 70, 0.45, 30 + i); candles(ax, c, 32 + i, wick=0.5); ax.set_ylim(20, 78)
    ax.set_title(lab, fontsize=22, weight="bold", color=GREEN if i == 0 else AMBER, loc="left", pad=10)
    for (a, b), s in shoulders:
        j = ext(c, int(a * 69), int(b * 69), np.argmax); mark(ax, j, c[j] + 1.5, s, AMBER, 4)
    if i == 0:  # fallende Hochs nach rechter Schulter
        hs = [ext(c, int(.58 * 69), int(.70 * 69), np.argmax), ext(c, int(.74 * 69), int(.82 * 69), np.argmax), ext(c, int(.86 * 69), int(.94 * 69), np.argmax)]
        for k, j in enumerate(hs, 1): num(ax, j + 0.5, c[j] + 9 if k == 1 else c[j] + 5, k, RED if k == 3 else MUTED)
        lows = [ext(c, int(.24 * 69), int(.32 * 69), np.argmin), ext(c, int(.50 * 69), int(.58 * 69), np.argmin)]
        xx = np.array([lows[0], 69]); yy = np.interp(xx, lows, [c[lows[0]], c[lows[1]]])
        ax.plot(xx, yy, color=MUTED, ls=":", lw=2, zorder=5)
        ax.text(lows[0], c[lows[0]] - 4, "Nackenlinie (andere Bücher)", color=MUTED, fontsize=14)
foot(fig, "Basis: Pistolese · Nackenlinie: Ergänzung"); save(fig, "R03_kopf_schulter.png")

# ---------- R04 Doppeltop ----------
DT = [(0, 24), (.30, 50), (.38, 66), (.50, 52), (.62, 66), (.70, 56), (.76, 61), (.82, 50), (.88, 54), (1, 36)]
cl = path(DT, N, 0.55, 40)
fig, ax, _ = frame("Doppeltop (Double Top)", "Zwei Hochs auf etwa gleicher Höhe – zweite Chance zum Verkaufen", vol=False)
candles(ax, cl, 41); ax.set_ylim(14, 80)
t1 = ext(cl, 28, 42, np.argmax); t2 = ext(cl, 50, 62, np.argmax)
mark(ax, t1, cl[t1] + 1.5, "Top 1", AMBER, 4.5); mark(ax, t2, cl[t2] + 1.5, "Top 2", AMBER, 4.5)
ax.plot([t1, t2], [cl[t1] + 1.5] * 2, color=AMBER, ls="--", lw=2, zorder=5)
hs = [t2, ext(cl, 64, 72, np.argmax), ext(cl, 75, 82, np.argmax)]
for k, j in enumerate(hs, 1):
    if k > 1: num(ax, j, cl[j] + 6, k, RED if k == 3 else MUTED)
label(ax, hs[2] + 2, cl[hs[2]] + 9, "Abwärtstrend bestätigt", RED, 18)
tag(fig, "WARNSIGNAL", RED)
foot(fig, "Basis: Pistolese", framed=True); save(fig, "R04_doppeltop.png")


# ---------- Untertassen (Top / Boden) ----------
def saucer(name, title, sub, top, zones, verdict, vcol, seed):
    t = np.linspace(0, 1, N)
    base = 70 - 130 * (t - .5) ** 2 if top else 30 + 130 * (t - .5) ** 2
    rng = np.random.default_rng(seed)
    bumps = 2.2 * np.sin(t * 40) * np.exp(-((t - .5) / .25) ** 2)
    c = base + bumps + rng.normal(0, 0.7, N)
    fig, ax, axv = frame(title, sub, vol=not top)
    candles(ax, c, seed + 1); ax.set_ylim(c.min() - 10, c.max() + 12)
    edges = [0, int(.32 * N), int(.68 * N), N]
    cols_ = [GREEN, AMBER, RED] if top else [RED, AMBER, GREEN]
    for k, (s, col) in enumerate(zip(zones, cols_)):
        ax.axvspan(edges[k] - .5, edges[k + 1] - .5, color=col, alpha=0.08 if k != 1 else 0.14, zorder=1)
        ax.text((edges[k] + edges[k + 1]) / 2, c.max() + 8, s, color=col, fontsize=22, weight="bold", ha="center")
    if not top:
        v = vol(N, spikes=[(int(.75 * N), N, 2.2)], seed=seed + 2)
        volume(axv, v, [AMBER if i >= int(.75 * N) else GREYBAR for i in range(N)])
    foot(fig, "Basis: Pistolese", framed=True); save(fig, name)


saucer("R05_untertassen_top.png", "Untertassen-Top (Rounding Top)", "Kein dramatischer Moment – deshalb bemerken viele den Wechsel zu spät",
       True, ["Aufwärtstrend", "Distribution", "Abwärtstrend"], "Leise Übergabe", AMBER, 50)

# ---------- R06 Umgekehrte Kopf-Schulter ----------
IHS = [(0, 76), (.22, 50), (.30, 40), (.38, 50), (.50, 26), (.60, 48), (.70, 39), (.78, 52), (.84, 49), (1, 72)]
cl = path(IHS, N, 0.55, 60)
fig, ax, axv = frame("Umgekehrte Kopf-Schulter (Inverse Head and Shoulders)", "Dreistufiger Prozess nach langem Rückgang")
candles(ax, cl, 61); ax.set_ylim(4, 86)
for (a, b, s1, s2) in [(22, 36, "Schulter 1", "Zermürbung"), (38, 54, "Kopf", "Panik"), (58, 68, "Schulter 2", "Aufgabe")]:
    j = ext(cl, a, b, np.argmin); mark(ax, j, cl[j] - 1.5, s1, AMBER, -5.5)
    ax.text(j, cl[j] - 12, s2, color=WHITE, fontsize=19, ha="center", weight="bold")
bo = int(.78 * N); ax.axvline(bo, color=MUTED, lw=1, ls=":")
label(ax, bo + 1, 8, "Ausbruch", MUTED, 16)
v = vol(N, spikes=[(bo, N, 2.6)], seed=62); volume(axv, v, [AMBER if i >= bo else GREYBAR for i in range(N)])
axv.text(0.5, max(v) * 0.9, "Volumen", color=MUTED, fontsize=16)
tag(fig, "Signal: Ausbruch mit Volumen", GREEN, size=26)
foot(fig, "Basis: Pistolese", framed=True); save(fig, "R06_umgekehrte_kopf_schulter.png")

# ---------- R07 Doppelboden ----------
DB = [(0, 76), (.28, 46), (.36, 30), (.46, 50), (.58, 30), (.70, 46), (.76, 51), (.84, 58), (1, 72)]
cl = path(DB, N, 0.55, 70)
fig, ax, axv = frame("Doppelboden (Double Bottom)", "Verkaufsdruck erschöpft – Ausbruch über den Widerstand mit Volumen")
candles(ax, cl, 71); ax.set_ylim(16, 86)
b1 = ext(cl, 28, 40, np.argmin); b2 = ext(cl, 46, 60, np.argmin)
mark(ax, b1, cl[b1] - 1.5, "Bottom 1", AMBER, -4.8); mark(ax, b2, cl[b2] - 1.5, "Bottom 2", AMBER, -4.8)
r = cl[ext(cl, 38, 46, np.argmax)] + 1.5
ax.axhline(r, color=RED, ls="--", lw=2.5, xmin=0.3, zorder=2); label(ax, 28, r + 1.5, "Widerstand", RED, 18)
bo = next(i for i in range(60, N) if cl[i] > r)
ax.axvline(bo, color=MUTED, lw=1, ls=":"); label(ax, bo + 1, 19, "Ausbruch", MUTED, 16)
v = vol(N, spikes=[(bo, N, 2.5)], seed=72); volume(axv, v, [AMBER if i >= bo else GREYBAR for i in range(N)])
tag(fig, "KAUFSIGNAL", GREEN)
foot(fig, "Basis: Pistolese", framed=True); save(fig, "R07_doppelboden.png")

saucer("R08_untertassen_boden.png", "Untertassen-Boden (Rounding Bottom)", "Kaufen erst, wenn der Aufwärtstrend bestätigt ist",
       False, ["Abwärtstrend", "Akkumulation", "Aufwärtstrend"], "Kenner sammeln ein", AMBER, 80)


# ---------- R09 Finger weg ----------
def stop(ax, x, y, r):
    ax.add_patch(RegularPolygon((x, y), 8, radius=r, orientation=np.pi / 8, color=RED, zorder=11, transform=ax.transAxes))
    ax.text(x, y, "STOP", color=WHITE, fontsize=20, weight="bold", ha="center", va="center", zorder=12, transform=ax.transAxes)


fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
fig.text(0.06, 0.90, "Drei Charts, bei denen du die Finger lässt", fontsize=40, weight="bold")
rng = np.random.default_rng(90)
mini = [("Flatline", "Kurs bewegt sich kaum", path([(0, 30), (1, 30.5)], 60, 0.25, 91), (20, 45)),
        ("Chaos", "sprunghaft, kein Muster", 45 + np.cumsum(rng.normal(0, 3.2, 60)) * 0.6 + rng.normal(0, 4, 60), None),
        ("Senkrecht", "parabolische Kurve", 20 + 60 * np.linspace(0, 1, 60) ** 4 + rng.normal(0, 0.4, 60), None)]
for i, (t_, s_, c, yl) in enumerate(mini):
    x0 = 0.05 + i * 0.31
    ax = fig.add_axes([x0, 0.17, 0.28, 0.58]); style(ax); ax.set_yticks([])
    candles(ax, c, 92 + i, wick=0.4 if i == 0 else 1.2)
    if yl: ax.set_ylim(*yl)
    ax.set_title(t_, fontsize=34, weight="bold", loc="left", pad=12)
    fig.text(x0, 0.12, s_, fontsize=20, color=MUTED)
    stop(ax, 0.86, 0.86, 0.11)
foot(fig, "Basis: Pistolese"); save(fig, "R09_finger_weg.png")

# ---------- R10 Marktphasen ----------
fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
fig.text(0.06, 0.90, "Das große Bild: drei Marktphasen", fontsize=40, weight="bold")
fig.text(0.06, 0.855, "Stil an die Phase anpassen – Flexibilität ist der Schlüssel", fontsize=20, color=MUTED)
tiles = [("Bullenmarkt", [(0, 30), (1, 70)], GREEN, "Bodenmuster, beginnende\nAufwärtstrends", "→ offensiver"),
         ("Seitwärtsmarkt", [(0, 50), (.25, 58), (.5, 44), (.75, 57), (1, 50)], AMBER, "Keine klare Richtung", "→ beobachten"),
         ("Bärenmarkt", [(0, 70), (1, 30)], RED, "Topmuster, beginnende\nAbwärtstrends", "→ vorsichtiger")]
for i, (t_, pts, col, d1, d2) in enumerate(tiles):
    x0 = 0.06 + i * 0.30
    fig.patches.append(FancyBboxPatch((x0, 0.14), 0.27, 0.64, boxstyle="round,pad=0,rounding_size=0.015",
                                      transform=fig.transFigure, facecolor="#111B2E", edgecolor=col, lw=3, zorder=-1))
    fig.text(x0 + 0.02, 0.72, t_, fontsize=32, weight="bold", color=col)
    ax = fig.add_axes([x0 + 0.02, 0.42, 0.23, 0.26]); style(ax); ax.set_yticks([]); ax.set_facecolor("#111B2E")
    ax.plot(path(pts, 50, 1.2, 100 + i), color=col, lw=3.5); ax.set_ylim(20, 80)
    fig.text(x0 + 0.02, 0.31, d1, fontsize=21, color=WHITE, va="top", linespacing=1.4)
    fig.text(x0 + 0.02, 0.18, d2, fontsize=28, color=col, weight="bold")
foot(fig, "Basis: Pistolese", hypo=False); save(fig, "R10_marktphasen.png")

# ---------- R11 Checkliste ----------
fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
fig.text(0.08, 0.86, "Die Trendwende-Checkliste", fontsize=48, weight="bold")
items = ["Gab es vorher einen langen Trend?", "Ist das Muster vollständig – oder rätst du noch?",
         "Ist der neue Trend bestätigt (drittes Hoch oder Tief)?", "Kommt beim Ausbruch nach oben Volumen dazu?",
         "Wo steigst du aus, wenn es scheitert – und wie groß ist die Position?"]
for i, s in enumerate(items):
    y = 0.70 - i * 0.12; colr = AMBER if i == 4 else GREEN
    fig.text(0.08, y, "✓", fontsize=44, color=colr, weight="bold", va="center")
    fig.text(0.13, y, f"{i+1}   {s}", fontsize=32, va="center")
fig.text(0.13, 0.70 - 4 * 0.12 - 0.05, "Ergänzung des Kanals – nicht aus dem Buch", fontsize=16, color=AMBER)
fig.text(0.08, 0.06, "Screenshot machen.", fontsize=22, color=MUTED); fig.text(0.96, 0.035, FOOT, fontsize=13, color=MUTED, ha="right")
save(fig, "R11_checkliste.png")

# ---------- R12 Test ----------
qa = [("A", path([(0, 26), (.40, 56), (.50, 66), (.58, 56), (.66, 66), (.74, 58), (.80, 61), (.88, 52), (.92, 55), (1, 44)], 64, 0.5, 120), "Doppeltop", RED),
      ("B", path([(0, 70), (.30, 44), (.45, 36), (.60, 37), (.70, 43), (.76, 41), (.84, 50), (.88, 48), (1, 60)], 64, 0.5, 121), "Untertassen-Boden", GREEN),
      ("C", path([(0, 45), (1, 45.6)], 64, 0.25, 122), "Flatline", AMBER)]
for SHOW, fn in ((0, "R12_test"), (1, "R12_test_A"), (2, "R12_test_AB"), (3, "R12_test_loesung")):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
    fig.text(0.5, 0.90, "Teste dich: Welches Muster ist das?", fontsize=46, weight="bold", ha="center")
    for i, (L, c, ans, ac) in enumerate(qa):
        x0 = 0.05 + i * 0.31
        ax = fig.add_axes([x0, 0.22, 0.28, 0.56]); style(ax); ax.set_yticks([])
        candles(ax, c, 130 + i, wick=0.4 if i == 2 else 0.8); ax.set_ylim(20, 76)
        ax.set_title(L, fontsize=40, weight="bold", loc="left")
        if i < SHOW: fig.text(x0 + 0.14, 0.12, ans, fontsize=30, weight="bold", color=ac, ha="center")
    fig.text(0.05, 0.035, HYPO, fontsize=13, color=MUTED)
    save(fig, fn + ".png")
print("R01–R12 ok")


# ---------- Short: quadratischer Chart (parabolische Kurve) ----------
fig = plt.figure(figsize=(10.8, 10.8), dpi=100); ax = fig.add_axes([0.08, 0.1, 0.86, 0.8]); style(ax); ax.set_yticks([])
t = np.linspace(0, 1, 70); c = 20 + 70 * t ** 5 + np.random.default_rng(5).normal(0, 0.5, 70)
candles(ax, c, 140, wick=0.6); ax.set_ylim(10, 100)
ax.text(2, 92, "Parabolische Kurve", color=AMBER, fontsize=34, weight="bold")
save(fig, "S01_parabolisch.png")
print("short ok")
