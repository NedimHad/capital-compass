import sys; sys.path.insert(0, "/home/claude/gfx")
from brand import *

N = 80
RANGE_PTS = [(0, 48), (.08, 58), (.18, 42), (.29, 58.5), (.40, 42.5), (.51, 58), (.62, 42), (.73, 57.5)]


def vol_series(n, base=10, spikes=(), seed=3, scale=1.0):
    rng = np.random.default_rng(seed)
    v = base + rng.normal(0, 1.8, n)
    for a, b, m in spikes:
        v[a:b] *= m
    return np.clip(v * scale, 2, None)


def range_base(ax, lines=True):
    if lines:
        ax.axhline(60, color=RED, ls="--", lw=2.5, zorder=2)
        ax.axhline(40, color=GREEN, ls="--", lw=2.5, zorder=2)
        label(ax, 1, 61.2, "Widerstand (Resistance)", RED)
        label(ax, 1, 37.2, "Unterstützung (Support)", GREEN)


# L04 Range
fig, ax, _ = frame("Die Handelsspanne (Trading Range)", "Der Kurs pendelt zwischen Käufern unten und Verkäufern oben", vol=False)
c = path(RANGE_PTS + [(1, 50)], N, 0.8, 11)
candles(ax, c, 4); range_base(ax); ax.set_ylim(30, 70)
save(fig, "L04_range.png")

# L05 Range trading zones
fig, ax, _ = frame("So handeln Profis die Range", "Kauf nach kleinem Abprall von unten · Verkauf nach kleinem Rücksetzer von oben", vol=False)
candles(ax, c, 4); range_base(ax); ax.set_ylim(30, 70)
ax.axhspan(41, 45, color=GREEN, alpha=0.15, zorder=1); ax.axhspan(55, 59, color=RED, alpha=0.15, zorder=1)
label(ax, 66, 42.3, "Kauf-Zone", GREEN); label(ax, 66, 56.3, "Verkauf-Zone", RED)
save(fig, "L05_range_trading.png")

# breakout scenarios: first 55 candles range, then event
def scenario(name, title, sub, after_pts, vols, verdict, vcolor, seed=21):
    pts = RANGE_PTS[:6] + [(0.70, 57)] + after_pts
    cl = path(pts, N, 0.7, seed)
    fig, ax, axv = frame(title, sub)
    candles(ax, cl, seed + 1); range_base(ax); ax.set_ylim(28, 82)
    ax.axvline(56, color=MUTED, lw=1, ls=":", zorder=1)
    label(ax, 57, 78, "Ausbruch", MUTED, 16)
    v, cols = vols
    volume(axv, v, cols)
    axv.text(0.5, max(v) * 0.92, "Volumen", color=MUTED, fontsize=16)
    axv.text(1, np.mean(v[:40]) * 1.12, "Ø-Volumen", color=MUTED, fontsize=13)
    fig.text(0.94, 0.80, verdict, fontsize=34, weight="bold", color=vcolor, ha="right")
    save(fig, name)
    return cl

def cols(n, a, color, base=GREYBAR):
    return [color if i >= a else base for i in range(n)]

scenario("L07_breakout_high_volume.png", "Fall 1: Ausbruch mit hohem Volumen", "Viele neue Käufer steigen ein – Volumen bleibt auch danach hoch",
         [(0.76, 63), (0.88, 70), (1, 75)], (vol_series(N, spikes=[(52, 80, 2.6)]), cols(N, 52, AMBER)), "✓ STARK", GREEN)
scenario("L08_breakout_low_volume.png", "Fall 2: Ausbruch mit wenig Volumen", "Kaum neue Käufer – der Ausbruch ist schwach, nicht automatisch falsch",
         [(0.76, 62), (0.88, 63), (1, 62.5)], (vol_series(N, spikes=[(54, 80, 1.15)]), cols(N, 54, MUTED)), "? SCHWACH", AMBER)
scenario("L09_false_breakout.png", "Fall 3: Fehlausbruch (Bull Trap)", "Kurs sagt: kaufen. Volumen sagt: niemand da.",
         [(0.75, 63.5), (0.80, 62), (0.88, 52), (1, 47)], (vol_series(N, spikes=[(54, 64, 1.05)]), cols(N, 99, MUTED)), "× FALLE", RED)

# L10 breakdown
pts = RANGE_PTS[:6] + [(0.70, 43), (0.76, 37), (0.88, 31), (1, 27)]
cl = path(pts, N, 0.7, 31)
fig, ax, axv = frame("Fall 4: Bruch nach unten mit hohem Volumen", "Wer etwas weiß, verkauft – andere folgen")
candles(ax, cl, 32); range_base(ax); ax.set_ylim(18, 72)
v = vol_series(N, spikes=[(54, 80, 2.4)], seed=33)
volume(axv, v, cols(N, 54, RED))
fig.text(0.94, 0.80, "! WARNSIGNAL", fontsize=34, weight="bold", color=RED, ha="right")
save(fig, "L10_breakdown_high_volume.png")

# L06 volume compare: two small panels
fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
fig.text(0.06, 0.92, "Gleicher Kurs. Andere Geschichte.", fontsize=40, weight="bold")
fig.text(0.06, 0.875, "Entscheidend ist das Volumen im Vergleich zum eigenen Durchschnitt", fontsize=20, color=MUTED)
cl = path([(0, 50), (.6, 50.5), (1, 58)], 40, 0.5, 41)
for i, (mult, colr, lab) in enumerate([(1.05, MUTED, "Volumen ≈ normal"), (3.0, AMBER, "Volumen 3× höher")]):
    x0 = 0.06 + i * 0.47
    ax = fig.add_axes([x0, 0.40, 0.42, 0.42]); axv = fig.add_axes([x0, 0.13, 0.42, 0.22])
    style(ax); candles(ax, cl, 42); ax.set_ylim(44, 62)
    v = vol_series(40, spikes=[(26, 40, mult)], seed=43)
    volume(axv, v, cols(40, 26, colr))
    axv.set_title(lab, color=colr, fontsize=22, weight="bold", loc="left", pad=8)
fig.text(0.06, 0.035, HYPO, fontsize=13, color=MUTED); fig.text(0.96, 0.035, "Capital Compass · @CapitalCompass_DE", fontsize=13, color=MUTED, ha="right")
save(fig, "L06_volume_compare.png")

# L11 asymmetry
fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
fig.text(0.5, 0.91, "Steigen braucht Käufer. Fallen braucht nur fehlende Käufer.", fontsize=36, weight="bold", ha="center")
for i, (pts, mult, colr, lab) in enumerate([
        ([(0, 40), (1, 62)], 2.4, GREEN, "Nach oben: braucht hohes Volumen"),
        ([(0, 62), (1, 40)], 0.75, RED, "Nach unten: geht auch mit wenig Volumen")]):
    x0 = 0.06 + i * 0.47
    ax = fig.add_axes([x0, 0.40, 0.42, 0.42]); axv = fig.add_axes([x0, 0.13, 0.42, 0.22])
    style(ax); candles(ax, path(pts, 45, 0.7, 50 + i), 52 + i); ax.set_ylim(34, 68)
    ax.set_title(lab, color=colr, fontsize=22, weight="bold", loc="left", pad=8)
    v = vol_series(45, spikes=[(0, 45, mult)], seed=55)
    axv.set_ylim(0, 32); volume(axv, v, [AMBER if mult > 1 else GREYBAR] * 45, avg=False)
    axv.axhline(10, color=MUTED, ls="--", lw=1.5)
fig.text(0.06, 0.035, HYPO, fontsize=13, color=MUTED); fig.text(0.96, 0.035, "Basis: Pistolese, Kap. 2", fontsize=13, color=MUTED, ha="right")
save(fig, "L11_asymmetry.png")

# Triangles
def triangle(name, title, sub, top, bot, after, vmult, verdict, vcol, seed):
    # top/bot: functions of t in [0,0.72]
    n = N; t = np.linspace(0, 1, n)
    k = int(0.72 * n)
    osc = np.cos(np.linspace(0, 9 * np.pi, k)) * 0.5 + 0.5
    tt = t[:k]
    seg = bot(tt) + (top(tt) - bot(tt)) * osc
    rest = np.interp(t[k:], [t[k], 1], [seg[-1], after])
    rng = np.random.default_rng(seed)
    cl = np.r_[seg, rest] + rng.normal(0, 0.5, n)
    fig, ax, axv = frame(title, sub)
    candles(ax, cl, seed); ax.set_ylim(25, 85)
    tl = np.linspace(0, 0.8, 50)
    ax.plot(tl * (n - 1), top(tl), color=RED, lw=2.5, ls="--"); ax.plot(tl * (n - 1), bot(tl), color=GREEN, lw=2.5, ls="--")
    v = vol_series(n, spikes=[(k - 6, n, vmult)], seed=seed + 1)
    v[:k - 6] *= np.linspace(1.0, 0.65, k - 6)
    volume(axv, v, cols(n, k - 6, AMBER if vmult > 1.3 else MUTED))
    fig.text(0.94, 0.80, verdict, fontsize=30, weight="bold", color=vcol, ha="right")
    save(fig, name); return cl

triangle("L12_triangle_symmetric.png", "Symmetrisches Dreieck", "Beide Seiten gleich entschlossen – Richtung offen, Volumen kann ankündigen",
         lambda t: 72 - 30 * t, lambda t: 38 + 22 * t, 76, 2.4, "Ausbruch ↑ mit Volumen", GREEN, 61)
triangle("L13_triangle_ascending.png", "Aufsteigendes Dreieck", "Fester Widerstand, steigende Tiefs – Käufer drängen (Tendenz ↑, keine Garantie)",
         lambda t: 65 + 0 * t, lambda t: 38 + 30 * t, 78, 2.4, "Erst nach Ausbruch kaufen", AMBER, 71)
triangle("L14_triangle_descending.png", "Absteigendes Dreieck", "Feste Unterstützung, fallende Hochs – Verkäufer drängen",
         lambda t: 70 - 32 * t, lambda t: 42 + 0 * t, 30, 1.0, "Bruch ↓ – auch ohne Volumen", RED, 81)

# L15 measured move (ascending triangle)
n = N; k = int(0.72 * n)
t = np.linspace(0, 1, n); osc = np.cos(np.linspace(0, 9 * np.pi, k)) * 0.5 + 0.5
top = lambda t: 55 + 0 * t; bot = lambda t: 30 + 30 * t
seg = bot(t[:k]) + (top(t[:k]) - bot(t[:k])) * osc
cl = np.r_[seg, np.interp(t[k:], [t[k], 1], [seg[-1], 82])] + np.random.default_rng(9).normal(0, 0.5, n)
fig, ax, _ = frame("Kursziel: Höhe des Dreiecks", "Breiteste Stelle messen und vom Ausbruchspunkt abtragen – Orientierung, kein Versprechen", vol=False)
candles(ax, cl, 9); ax.set_ylim(20, 90)
tl = np.linspace(0, 0.8, 50)
ax.plot(tl * (n - 1), top(tl), color=RED, lw=2.5, ls="--"); ax.plot(tl * (n - 1), bot(tl), color=GREEN, lw=2.5, ls="--")
ax.set_xlim(-9, N + 1)
ax.annotate("", xy=(-1.5, 55), xytext=(-1.5, 30), arrowprops=dict(arrowstyle="<->", color=AMBER, lw=3))
label(ax, -8.5, 41, "Höhe H", AMBER, 20)
xb = k + 1
ax.annotate("", xy=(xb, 80), xytext=(xb, 55), arrowprops=dict(arrowstyle="<->", color=AMBER, lw=3))
ax.axhline(80, color=AMBER, lw=1.5, ls=":", xmin=0.6)
label(ax, xb + 1.5, 66, "≈ H", AMBER, 20); label(ax, xb + 1.5, 81.5, "Orientierungsziel", AMBER, 16)
save(fig, "L15_measured_move.png")

# L16 market volume
fig, ax, axv = frame("Volumen im Gesamtmarkt", "Index ↑ + Volumen ↑ = Rückenwind · Index ↑ + Volumen ↓ = Vorsicht")
cl = path([(0, 40), (.3, 44), (1, 66)], N, 0.5, 91)
ax.plot(np.arange(N), cl, color=WHITE, lw=3); ax.set_ylim(26, 72)
v = vol_series(N, spikes=[(30, 80, 1.8)], seed=92)
volume(axv, v, cols(N, 30, AMBER), avg=False)
for (a, b, s, y, colr) in [(30, 32, "1–2 Tage: kurzfristig", 37, MUTED), (30, 40, "1–2 Wochen: mittelfristig", 33, AMBER), (30, 52, "~1 Monat: Basis für längeren Anstieg", 29, GREEN)]:
    ax.plot([a, b], [y, y], color=colr, lw=5, solid_capstyle="butt"); label(ax, b + 1, y - 0.8, s, colr, 16)
save(fig, "L16_market_volume.png")

# L17 checklist
fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
fig.text(0.08, 0.86, "Die Ausbruchs-Checkliste", fontsize=48, weight="bold")
items = ["Gibt es eine klare Struktur (Range oder Dreieck)?", "Hat der Kurs die Grenze wirklich überwunden?",
         "Liegt das Volumen deutlich über dem Durchschnitt?", "Bleibt das Volumen in den Tagen danach hoch?",
         "Ist der Ausstieg geplant, falls du falsch liegst?"]
for i, s in enumerate(items):
    y = 0.70 - i * 0.12
    colr = AMBER if i == 4 else GREEN
    fig.text(0.08, y, "✓", fontsize=44, color=colr, weight="bold", va="center")
    fig.text(0.13, y, f"{i+1}   {s}", fontsize=32, va="center")
fig.text(0.13, 0.70 - 4 * 0.12 - 0.05, "Ergänzung des Kanals – nicht aus dem Buch", fontsize=16, color=AMBER)
fig.text(0.08, 0.06, "Screenshot machen.", fontsize=22, color=MUTED); fig.text(0.96, 0.035, "Capital Compass · @CapitalCompass_DE", fontsize=13, color=MUTED, ha="right")
save(fig, "L17_checklist.png")

# L18 ideal vs real
fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
fig.text(0.5, 0.90, "Lehrbuch ≠ Realität", fontsize=46, weight="bold", ha="center")
for i, (noise, lab) in enumerate([(0.2, "Idealisiert (wie im Buch)"), (2.4, "Realistisch: unsauber, Fehlsignale")]):
    ax = fig.add_axes([0.06 + i * 0.47, 0.14, 0.42, 0.64]); style(ax)
    candles(ax, path(RANGE_PTS + [(.8, 61), (1, 66)], 70, noise, 100 + i), 102, wick=0.4 + noise * 0.6)
    ax.axhline(60, color=RED, ls="--", lw=2); ax.axhline(40, color=GREEN, ls="--", lw=2); ax.set_ylim(28, 76)
    ax.set_title(lab, fontsize=24, weight="bold", color=GREEN if i == 0 else AMBER, loc="left", pad=10)
fig.text(0.06, 0.035, HYPO, fontsize=13, color=MUTED)
save(fig, "L18_ideal_vs_real.png")

# L19 quiz
for SHOW in (True, False):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100)
    fig.text(0.5, 0.90, "Teste dich: A, B oder C?", fontsize=46, weight="bold", ha="center")
    specs = [("A", [(0, 48), (.6, 50), (.7, 58), (1, 68)], (45, 3.0), AMBER, "STARK", GREEN),
             ("B", [(0, 48), (.6, 50), (.7, 57), (1, 59)], (45, 1.1), MUTED, "SCHWACH", AMBER),
             ("C", [(0, 52), (.6, 50), (.7, 43), (1, 36)], (45, 0.8), GREYBAR, "WARNSIGNAL", RED)]
    for i, (L, pts, (a, m), vc, ans, ac) in enumerate(specs):
        x0 = 0.05 + i * 0.31
        ax = fig.add_axes([x0, 0.36, 0.28, 0.42]); axv = fig.add_axes([x0, 0.17, 0.28, 0.16]); style(ax)
        candles(ax, path(pts, 64, 0.5, 120 + i), 130 + i)
        ax.axhline(55 if i < 2 else 45, color=RED if i < 2 else GREEN, ls="--", lw=2); ax.set_ylim(30, 72)
        ax.set_title(L, fontsize=40, weight="bold", loc="left")
        v = vol_series(64, spikes=[(a, 64, m)], seed=140 + i); volume(axv, v, cols(64, a, vc))
        if SHOW: fig.text(x0 + 0.14, 0.09, ans, fontsize=26, weight="bold", color=ac, ha="center")
    fig.text(0.05, 0.035, HYPO + " · Lösungen erst nach Countdown einblenden", fontsize=13, color=MUTED)
    save(fig, "L19_quiz_loesung.png" if SHOW else "L19_quiz.png")


# Thumbnail 1280x720
fig = plt.figure(figsize=(12.8, 7.2), dpi=100)
for i, (pts, mult, vc, word, wc, mark) in enumerate([
        ([(0, 48), (.55, 52), (.65, 62), (1, 80)], 3.2, AMBER, "ECHT", GREEN, "✓"),
        ([(0, 48), (.55, 52), (.68, 63), (1, 44)], 0.9, GREYBAR, "FALLE", RED, "×")]):
    x0 = 0.02 + i * 0.50
    ax = fig.add_axes([x0, 0.30, 0.46, 0.46]); axv = fig.add_axes([x0, 0.04, 0.46, 0.24]); style(ax, yt=False)
    candles(ax, path(pts, 34, 0.4, 200 + i), 210 + i, wick=0.5); ax.axhline(56, color=WHITE, ls="--", lw=2); ax.set_ylim(38, 86)
    v = vol_series(34, spikes=[(18, 34, mult)], seed=220); axv.set_ylim(0, 40); volume(axv, v, cols(34, 18, vc), avg=False)
    fig.text(x0 + 0.23, 0.84, f"{word} {mark}", fontsize=74, weight="bold", color=wc, ha="center")
fig.add_artist(plt.Line2D([0.5, 0.5], [0.03, 0.97], color=WHITE, lw=3, alpha=0.6))
fig.text(0.5, 0.52, "?", fontsize=90, weight="bold", color=AMBER, ha="center", va="center")
fig.savefig("/home/claude/out/thumbnail_entwurf.png", facecolor=BG); plt.close(fig)
print("ok")
