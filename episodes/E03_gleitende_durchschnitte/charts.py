"""E03 'Gleitende Durchschnitte' – Grafiken R01–R13 + Short (Brand-Stil aus brand.py). Alle Kurse hypothetisch."""
import sys; sys.path.insert(0, "/home/claude/gfx")
from brand import *
import brand as _b
from matplotlib.patches import FancyBboxPatch, Rectangle
_save = _b.save
def save(fig, name): _save(fig, "E03_" + name)

FOOT = "Capital Compass · @CapitalCompass_DE"
BLUE = "#38BDF8"


def sma(c, n):
    out = np.full(len(c), np.nan)
    for i in range(n - 1, len(c)): out[i] = c[i - n + 1:i + 1].mean()
    return out


def ema(c, n):
    a = 2 / (n + 1); out = np.empty(len(c)); out[0] = c[0]
    for i in range(1, len(c)): out[i] = a * c[i] + (1 - a) * out[i - 1]
    out[:n - 1] = np.nan
    return out


def foot(fig, hypo=True):
    if hypo: fig.text(0.06, 0.035, HYPO, fontsize=13, color=MUTED)
    fig.text(0.96, 0.035, FOOT, fontsize=13, color=MUTED, ha="right")


def tag(fig, s, col=AMBER, x=0.94, y=0.80, size=30):
    fig.text(x, y, s, fontsize=size, weight="bold", color=col, ha="right")


def series(pts, n, noise, seed, warm=60):
    """Kursreihe mit Vorlauf für die Linie; zurück: (sichtbarer Kurs, volle Reihe)."""
    full = path([(0, pts[0][1])] + [(warm / (n + warm) + t * n / (n + warm), y) for t, y in pts], n + warm, noise, seed)
    return full


def vbars(axv, v, up):
    volume(axv, v, np.where(up, GREEN, RED), avg=True)


# ---------- R01 Hook ----------
full = series([(0, 40), (.35, 62), (.55, 70), (.70, 66), (.82, 58), (1, 50)], 120, 0.9, 11, 140)
m = sma(full, 120); c = full[140:]; ml = m[140:]
fig, ax, _ = frame("Die 200-Tage-Linie", "Monatelang darüber – dann rutscht der Kurs darunter", vol=False)
candles(ax, c, 12, wick=0.7); ax.plot(ml, color=AMBER, lw=4, zorder=6)
cross = next(i for i in range(60, len(c)) if c[i] < ml[i])
ax.scatter([cross], [c[cross]], s=900, facecolor="none", edgecolor=RED, lw=4, zorder=9)
label(ax, cross - 6, 44, "Unter der Linie", RED, 24)
label(ax, 14, 36.5, "Langer Durchschnitt", AMBER, 22)
ax.set_ylim(min(c.min(), np.nanmin(ml)) - 6, c.max() + 6)
tag(fig, "HINWEIS, KEIN BEWEIS", RED, size=26)
save(fig, "R01_hook_200.png")

# ---------- R02 Gleitendes Fenster ----------
full = series([(0, 40), (.4, 52), (.6, 48), (1, 64)], 80, 1.4, 21, 20)
c = full[20:]; ml = sma(full, 20)[20:]
fig, ax, _ = frame("Was ein gleitender Durchschnitt ist", "Mittelwert der letzten N Schlusskurse – das Fenster gleitet mit", vol=False)
candles(ax, c, 22, wick=0.9); ax.plot(ml, color=AMBER, lw=4, zorder=6)
lo, hi = c.min() - 5, c.max() + 5; ax.set_ylim(lo, hi + 4)
for x0, a in ((20, 0.10), (40, 0.16), (59, 0.28)):
    ax.add_patch(Rectangle((x0 - 0.5, lo), 20, hi - lo, facecolor=AMBER, alpha=a, edgecolor=AMBER, lw=1.5, zorder=1))
ax.annotate("", xy=(74, hi + 1.5), xytext=(28, hi + 1.5), arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=3, mutation_scale=28))
label(ax, 30, hi + 2.5, "Fenster gleitet: Ältester Tag raus, neuester rein", AMBER, 20)
label(ax, 1, lo + 1.5, "Zappelnder Kurs", MUTED, 18); label(ax, 66, ml[-1] - 9, "Ruhige Linie", AMBER, 20)
foot(fig); save(fig, "R02_fenster.png")

# ---------- R03 Rechenbeispiel ----------
fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
fig.text(0.06, 0.90, "Rechenbeispiel: 5-Tage-Durchschnitt", fontsize=40, weight="bold")
fig.text(0.06, 0.855, "Erfundene Zahlen – nur zur Veranschaulichung", fontsize=20, color=MUTED)
vals = [10, 11, 12, 13, 14, 15]
for row, (start, avg, col) in enumerate([(0, 12, GREEN), (1, 13, AMBER)]):
    y = 0.62 - row * 0.26
    fig.text(0.06, y + 0.05, f"Tag {start + 1}–{start + 5}", fontsize=24, color=MUTED, va="center")
    for k, v in enumerate(vals):
        x = 0.22 + k * 0.10; inside = start <= k < start + 5
        fc = "#1E3A2B" if inside and row == 0 else ("#3A2F0B" if inside else "#111B2E")
        ec = col if inside else GRID
        fig.patches.append(FancyBboxPatch((x, y), 0.08, 0.10, boxstyle="round,pad=0,rounding_size=0.01",
                                          transform=fig.transFigure, facecolor=fc, edgecolor=ec, lw=3))
        txt_col = WHITE if inside else "#475569"
        fig.text(x + 0.04, y + 0.05, f"{v} €", fontsize=30, weight="bold", color=txt_col, ha="center", va="center")
    fig.text(0.84, y + 0.05, f"Ø {avg} €", fontsize=44, weight="bold", color=col, va="center")
fig.text(0.22, 0.30, "Die 10 fällt raus, die 15 kommt dazu.", fontsize=26, color=WHITE)
fig.text(0.22, 0.20, "Die Linie läuft dem Kurs immer hinterher.", fontsize=34, color=AMBER, weight="bold")
foot(fig, hypo=False); save(fig, "R03_rechnung.png")

# ---------- R04 Längen 20/50/200 ----------
full = series([(0, 40), (.25, 58), (.40, 50), (.60, 66), (.75, 58), (1, 72)], 160, 1.2, 31, 200)
c = full[200:]
fig, ax, _ = frame("Die richtige Länge", "Kurz = schnell und nervös · lang = träge und stabil", vol=False)
candles(ax, c, 32, wick=0.8)
for n, col, lab in ((20, BLUE, "20 Tage"), (50, GREEN, "50 Tage"), (200, AMBER, "200 Tage")):
    ml = sma(full, n)[200:]; ax.plot(ml, color=col, lw=3.5, zorder=6)
    ax.text(len(c) + 1, ml[-1], lab, color=col, fontsize=20, weight="bold", va="center")
ax.set_xlim(-2, len(c) + 16)
foot(fig); save(fig, "R04_laengen.png")

# ---------- R05 SMA vs EMA ----------
full = series([(0, 40), (.45, 66), (.55, 68), (1, 44)], 110, 0.9, 41, 30)
c = full[30:]; s_ = sma(full, 30)[30:]; e_ = ema(full, 30)[30:]
fig, ax, _ = frame("SMA oder EMA?", "Die EMA gewichtet jüngere Tage stärker und dreht früher", vol=False)
candles(ax, c, 42, wick=0.7); ax.plot(s_, color=AMBER, lw=4, zorder=6); ax.plot(e_, color=BLUE, lw=4, zorder=6)
label(ax, 3, c.max() + 1, "SMA: alle Tage gleich", AMBER, 22)
label(ax, 3, c.max() - 3.5, "EMA: Neues zählt mehr", BLUE, 22)
pk_s = int(np.nanargmax(s_)); pk_e = int(np.nanargmax(e_))
for pk, col, yo in ((pk_e, BLUE, 3.5), (pk_s, AMBER, 6.5)):
    ax.scatter([pk], [(s_ if col == AMBER else e_)[pk]], s=500, facecolor="none", edgecolor=col, lw=3, zorder=9)
ax.text(pk_e - 14, e_[pk_e] + 6, "EMA dreht zuerst", color=BLUE, fontsize=19, weight="bold", ha="right")
ax.set_ylim(c.min() - 4, c.max() + 4)
foot(fig); save(fig, "R05_sma_ema.png")


def signal_chart(name, title, sub, pts, seed, n=50, warm=50, volspec=None, note=None, ncol=RED, mark_cross=None):
    full = series(pts, 100, 0.9, seed, warm); c = full[warm:]; ml = sma(full, n)[warm:]
    fig, ax, axv = frame(title, sub, vol=volspec is not None)
    candles(ax, c, seed + 1, wick=0.7); ax.plot(ml, color=AMBER, lw=4, zorder=6)
    ax.set_ylim(min(c.min(), np.nanmin(ml)) - 5, max(c.max(), np.nanmax(ml)) + 6)
    if mark_cross:
        sgn = mark_cross
        i = next(i for i in range(20, len(c)) if (c[i] - ml[i]) * sgn > 0 and (c[i - 1] - ml[i - 1]) * sgn <= 0)
        ax.scatter([i], [ml[i]], s=900, facecolor="none", edgecolor=ncol, lw=4, zorder=9)
    if note: label(ax, *note)
    if volspec is not None:
        rng = np.random.default_rng(seed + 5); v = 10 + rng.normal(0, 1.5, len(c))
        a, b, mult = volspec; v[a:b] *= mult; v = np.clip(v, 3, None)
        up = np.r_[True, np.diff(c) >= 0]; vbars(axv, v, up)
    save(fig, name)
    return c, ml


# ---------- R06–R09 die vier Signale ----------
signal_chart("R06_signal1.png", "Signal 1: Kurs fällt durch die Linie", "Nach langer Zeit darüber – Momentum kippt nach unten",
             [(0, 40), (.55, 66), (.68, 68), (.80, 60), (1, 50)], 61, mark_cross=-1, ncol=RED,
             note=(3, 70, "Monatelang über der Linie", GREEN, 22))
signal_chart("R07_signal2.png", "Signal 2: Kurs steigt durch die Linie", "Von unten nach oben – stärker mit steigendem Volumen",
             [(0, 66), (.45, 44), (.60, 46), (.75, 56), (1, 66)], 71, volspec=(68, 90, 1.8), mark_cross=1, ncol=GREEN,
             note=(60, 44, "Volumen zieht an", GREEN, 20))
signal_chart("R08_signal3.png", "Signal 3: Die Linie folgt dem Kurs nach oben", "Rücksetzer prallen ab – der Aufwärtstrend ist bestätigt",
             [(0, 40), (.2, 48), (.28, 45), (.45, 56), (.53, 52), (.72, 64), (.80, 60), (1, 72)], 81,
             note=(3, 74, "Linie zeigt nach oben", GREEN, 22))
signal_chart("R09_signal4.png", "Signal 4: Die Linie folgt dem Kurs nach unten", "Erholungen scheitern – der Abwärtstrend ist bestätigt",
             [(0, 72), (.2, 62), (.28, 66), (.45, 54), (.53, 58), (.72, 46), (.80, 50), (1, 38)], 91,
             note=(55, 72, "Kein Schnäppchen, sondern ein Trend", RED, 22))

# ---------- R10 Seitwärts-Falle ----------
full = series([(0, 50), (.12, 56), (.25, 46), (.38, 55), (.5, 45), (.62, 56), (.75, 46), (.88, 55), (1, 49)], 100, 0.8, 101, 20)
c = full[20:]; ml = sma(full, 20)[20:]
fig, ax, _ = frame("Die Seitwärts-Falle", "Flache Linie – der Kurs kreuzt sie ständig", vol=False)
candles(ax, c, 102, wick=0.7); ax.plot(ml, color=AMBER, lw=4, zorder=6)
xs = [i for i in range(1, len(c)) if (c[i] - ml[i]) * (c[i - 1] - ml[i - 1]) < 0]
for i in xs: ax.text(i, ml[i], "×", color=RED, fontsize=34, weight="bold", ha="center", va="center", zorder=10)
ax.set_ylim(38, 64)
label(ax, 2, 61.5, f"{len(xs)} Schnitte – keiner führt irgendwohin", RED, 22)
foot(fig); save(fig, "R10_seitwaerts.png")

# ---------- R11 Checkliste ----------
fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
fig.text(0.08, 0.86, "Deine Checkliste", fontsize=48, weight="bold")
items = ["Welche Länge – und passt sie zu meinem Tempo?", "Zeigt die Linie nach oben, nach unten oder ist sie flach?",
         "Wo steht der Kurs – über oder unter der Linie, und seit wann?", "Bestätigt das Volumen die Bewegung?",
         "Wo steige ich aus, wenn es falsch war – und wie groß ist die Position?"]
for i, s in enumerate(items):
    y = 0.70 - i * 0.12; colr = AMBER if i == 4 else GREEN
    fig.text(0.08, y, "✓", fontsize=44, color=colr, weight="bold", va="center")
    fig.text(0.13, y, f"{i+1}   {s}", fontsize=32, va="center")
fig.text(0.08, 0.06, "Screenshot machen.", fontsize=22, color=MUTED); fig.text(0.96, 0.035, FOOT, fontsize=13, color=MUTED, ha="right")
save(fig, "R11_checkliste.png")

# ---------- R12 Test ----------
def mini(pts, seed, n=15, warm=15, noise=0.6):
    full = path([(0, pts[0][1])] + [(warm / (64 + warm) + t * 64 / (64 + warm), y) for t, y in pts], 64 + warm, noise, seed)
    return full[warm:], sma(full, n)[warm:]


qa = [("A", mini([(0, 60), (.5, 40), (.7, 44), (1, 62)], 120), "Momentum dreht hoch", GREEN, (40, 60, 1.9)),
      ("B", mini([(0, 50), (.15, 56), (.3, 45), (.45, 55), (.6, 45), (.75, 55), (.9, 46), (1, 51)], 121), "Seitwärts: wenig Gewicht", AMBER, None),
      ("C", mini([(0, 70), (.25, 58), (.32, 62), (.55, 50), (.62, 54), (1, 38)], 122), "Abwärtstrend bestätigt", RED, None)]
for SHOW, fn in ((0, "R12_test"), (1, "R12_test_A"), (2, "R12_test_AB"), (3, "R12_test_loesung")):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
    fig.text(0.5, 0.90, "Teste dich: Was zeigt die Linie?", fontsize=46, weight="bold", ha="center")
    for i, (L, (c, ml), ans, ac, vs) in enumerate(qa):
        x0 = 0.05 + i * 0.31
        ax = fig.add_axes([x0, 0.34, 0.28, 0.46]); style(ax); ax.set_yticks([])
        candles(ax, c, 130 + i, wick=0.5); ax.plot(ml, color=AMBER, lw=3.5, zorder=6); ax.set_ylim(30, 76)
        ax.set_title(L, fontsize=40, weight="bold", loc="left")
        axv = fig.add_axes([x0, 0.22, 0.28, 0.10]); rng = np.random.default_rng(140 + i); v = 10 + rng.normal(0, 1.2, len(c))
        if vs: v[vs[0]:vs[1]] *= vs[2]
        axv.bar(np.arange(len(c)), v, color=GREYBAR, width=0.7); style(axv, yt=False)
        if i < SHOW: fig.text(x0 + 0.14, 0.12, ans, fontsize=28, weight="bold", color=ac, ha="center")
    fig.text(0.05, 0.035, HYPO, fontsize=13, color=MUTED)
    save(fig, fn + ".png")

# ---------- R13 Orientierungsmarke ----------
full = series([(0, 70), (.2, 58), (.3, 52), (.38, 58), (.5, 54), (.6, 60), (.72, 55), (.85, 62), (1, 68)], 120, 0.9, 131, 120)
c = full[120:]; ml = sma(full, 120)[120:]
fig, ax, _ = frame("Die Linie als Orientierungsmarke", "Viele schauen hin – deshalb reagiert der Kurs dort manchmal", vol=False)
candles(ax, c, 132, wick=0.7); ax.fill_between(np.arange(len(c)), ml - 1.8, ml + 1.8, color=AMBER, alpha=0.18, zorder=2)
ax.plot(ml, color=AMBER, lw=4, zorder=6); ax.set_ylim(min(c.min(), np.nanmin(ml)) - 6, max(c.max(), np.nanmax(ml)) + 7)
label(ax, 2, max(c.max(), np.nanmax(ml)) + 2.5, "Anlass zum Hinschauen – kein Knopf", AMBER, 24)
foot(fig); save(fig, "R13_orientierung.png")
print("R01–R13 ok")

# ---------- Short: quadratisch ----------
full = series([(0, 40), (.55, 66), (.68, 68), (.80, 60), (1, 50)], 80, 0.8, 141, 60)
c = full[60:]; ml = sma(full, 60)[60:]
for fn, cut, txt, col in (("S01_ueber_linie", 52, "Trend lebt", GREEN), ("S02_durchbruch", 80, "Durchbruch", RED)):
    fig = plt.figure(figsize=(10.8, 10.8), dpi=100); ax = fig.add_axes([0.08, 0.1, 0.86, 0.78]); style(ax); ax.set_yticks([])
    candles(ax, c[:cut], 142, wick=0.6); ax.plot(ml[:cut], color=AMBER, lw=5, zorder=6)
    ax.set_xlim(-2, 82); ax.set_ylim(min(c.min(), np.nanmin(ml)) - 4, c.max() + 8)
    ax.text(1, c.max() + 4, txt, color=col, fontsize=40, weight="bold")
    fig.text(0.08, 0.04, HYPO, fontsize=15, color=MUTED)
    save(fig, fn + ".png")
print("short ok")

# ---------- Thumbnail-Grafik (ohne Beschriftungen) ----------
full = series([(0, 40), (.35, 62), (.55, 70), (.70, 66), (.82, 58), (1, 50)], 120, 0.9, 11, 140)
m = sma(full, 120); c = full[140:]; ml = m[140:]
fig = plt.figure(figsize=(19.2, 10.8), dpi=100); ax = fig.add_axes([0.02, 0.08, 0.96, 0.84]); style(ax); ax.set_yticks([])
candles(ax, c, 12, wick=0.7); ax.plot(ml, color=AMBER, lw=6, zorder=6)
cross = next(i for i in range(60, len(c)) if c[i] < ml[i])
ax.scatter([cross], [c[cross]], s=1400, facecolor="none", edgecolor=RED, lw=5, zorder=9)
ax.set_ylim(min(c.min(), np.nanmin(ml)) - 4, c.max() + 4)
save(fig, "T01_thumb.png")
print("thumb ok")
