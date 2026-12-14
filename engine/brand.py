import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle, FancyArrowPatch

for f in fm.findSystemFonts():
    if "Inter" in f:
        try:
            fm.fontManager.addfont(f)
        except Exception:
            pass

BG = "#0B1220"; GRID = "#1E293B"; GREEN = "#22C55E"; RED = "#EF4444"
AMBER = "#F5B700"; WHITE = "#F8FAFC"; MUTED = "#94A3B8"; GREYBAR = "#475569"
plt.rcParams.update({
    "font.family": "Inter", "text.color": WHITE, "axes.facecolor": BG,
    "figure.facecolor": BG, "axes.edgecolor": BG, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.labelcolor": MUTED,
})
HYPO = "Hypothetisches Beispiel – keine echten Kursdaten"


def path(points, n, noise=0.6, seed=1):
    """Piecewise-linear close series through (t, price) waypoints, t in [0,1]."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, n)
    xs, ys = zip(*points)
    base = np.interp(t, xs, ys)
    return base + rng.normal(0, noise, n)


def ohlc(close, seed=2, wick=0.8):
    rng = np.random.default_rng(seed)
    o = np.r_[close[0], close[:-1]]
    hi = np.maximum(o, close) + np.abs(rng.normal(0, wick, len(close)))
    lo = np.minimum(o, close) - np.abs(rng.normal(0, wick, len(close)))
    return o, hi, lo, close


def candles(ax, close, seed=2, x0=0, alpha=1.0, wick=0.8):
    o, h, l, c = ohlc(close, seed, wick)
    x = np.arange(len(c)) + x0
    up = c >= o
    col = np.where(up, GREEN, RED)
    ax.vlines(x, l, h, colors=col, lw=1.6, alpha=alpha, zorder=3)
    ax.bar(x, np.maximum(np.abs(c - o), 0.15), bottom=np.minimum(o, c), width=0.62,
           color=col, alpha=alpha, zorder=4)
    return x


def volume(ax, v, colors, avg=True):
    x = np.arange(len(v))
    ax.bar(x, v, width=0.7, color=colors, zorder=3)
    if avg:
        ax.axhline(np.mean(v[:max(5, len(v)//2)]), color=MUTED, ls="--", lw=1.5, zorder=4)
    style(ax, yt=False)


def style(ax, yt=True):
    ax.grid(color=GRID, lw=1, zorder=0)
    ax.set_xticks([])
    if not yt:
        ax.set_yticks([])
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(labelsize=14)


def frame(title, subtitle=None, vol=True, size=(19.2, 10.8)):
    fig = plt.figure(figsize=size, dpi=100)
    if vol:
        ax = fig.add_axes([0.06, 0.36, 0.90, 0.48])
        axv = fig.add_axes([0.06, 0.11, 0.90, 0.21])
    else:
        ax = fig.add_axes([0.06, 0.11, 0.90, 0.73]); axv = None
    fig.text(0.06, 0.92, title, fontsize=40, weight="bold")
    if subtitle:
        fig.text(0.06, 0.875, subtitle, fontsize=20, color=MUTED)
    fig.text(0.06, 0.035, HYPO, fontsize=13, color=MUTED)
    fig.text(0.96, 0.035, "Capital Compass · @CapitalCompass_DE", fontsize=13, color=MUTED, ha="right")
    style(ax)
    return fig, ax, axv


def label(ax, x, y, s, color=WHITE, size=18, **kw):
    ax.text(x, y, s, color=color, fontsize=size, weight="bold", zorder=10, **kw)


def save(fig, name):
    fig.savefig(f"/home/claude/out/{name}", facecolor=BG)
    plt.close(fig)
