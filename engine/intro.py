"""Animated 5 s brand intro, 1920x1080 @30fps -> render/intro.mp4"""
import math, os, subprocess, sys
import cairocffi as cairo
from collections import namedtuple
sys.path.insert(0, "/home/claude/gfx")
from logo import NAVY, NAVY2, GREEN, AMBER, WHITE, MUTED, SLATE
GRID = (30/255, 41/255, 59/255)
TE = namedtuple('TE', 'x_bearing y_bearing width height x_advance y_advance')
W, H, FPS, DUR = 1920, 1080, 30, 5.0


def clamp(x): return min(max(x, 0.0), 1.0)
def seg(t, a, b): return clamp((t - a) / (b - a))
def out_cubic(x): return 1 - (1 - x) ** 3
def out_back(x, s=1.6): x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2


def bg(c):
    g = cairo.RadialGradient(W / 2, H / 2, 0, W / 2, H / 2, 1200)
    g.add_color_stop_rgb(0, *NAVY2); g.add_color_stop_rgb(1, *NAVY); c.set_source(g); c.paint()
    c.set_line_width(1); c.set_source_rgba(*GRID, 0.5)
    for x in range(0, W, 80): c.move_to(x, 0); c.line_to(x, H)
    for y in range(0, H, 80): c.move_to(0, y); c.line_to(W, y)
    c.stroke()


def compass(c, cx, cy, R, ring_p, tick_a, ang_deg, needle_a):
    c.set_line_width(R * 0.06); c.set_source_rgb(*WHITE)
    c.arc(cx, cy, R, -math.pi / 2, -math.pi / 2 + 2 * math.pi * ring_p); c.stroke()
    if tick_a > 0:
        r2 = R * 0.84
        c.set_line_width(R * 0.025); c.set_source_rgba(*MUTED, 0.8 * tick_a); c.arc(cx, cy, r2, 0, 2 * math.pi); c.stroke()
        for k in range(36):
            ang = k * math.pi / 18; major = k % 9 == 0; L = R * (0.16 if major else 0.08)
            c.set_line_width(R * (0.05 if major else 0.022)); c.set_source_rgba(*WHITE, (1 if major else 0.55) * tick_a)
            c.move_to(cx + r2 * math.cos(ang), cy + r2 * math.sin(ang))
            c.line_to(cx + (r2 - L) * math.cos(ang), cy + (r2 - L) * math.sin(ang)); c.stroke()
    if needle_a > 0:
        th = math.radians(ang_deg); ux, uy = math.cos(th), math.sin(th); px, py = -uy, ux
        Ln, wd = R * 0.70, R * 0.17
        for sign, col in ((1, GREEN), (-1, SLATE)):
            c.move_to(cx + sign * ux * Ln, cy + sign * uy * Ln)
            c.line_to(cx + px * wd, cy + py * wd); c.line_to(cx - px * wd, cy - py * wd); c.close_path()
            c.set_source_rgba(*col, needle_a); c.fill()
        c.set_source_rgba(*WHITE, needle_a); c.arc(cx, cy, R * 0.13, 0, 2 * math.pi); c.fill()
        c.set_source_rgba(*NAVY, needle_a); c.arc(cx, cy, R * 0.06, 0, 2 * math.pi); c.fill()


def frame(c, t):
    bg(c)
    R = 110; FONT = 118
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(FONT)
    wA = TE(*c.text_extents("CAPITAL ")).x_advance; wB = TE(*c.text_extents("COMPASS")).x_advance
    group = 2 * R + 70 + wA + wB; x0 = (W - group) / 2
    cx_final = x0 + R; tx = x0 + 2 * R + 70
    # compass: centre -> left
    mv = out_cubic(seg(t, 1.9, 2.6)); cx = W / 2 + (cx_final - W / 2) * mv; cy = H / 2 - 20 * mv
    scale = 1.25 - 0.25 * mv
    ring = out_cubic(seg(t, 0.15, 0.9)); ticks = seg(t, 0.6, 1.1)
    spin = seg(t, 0.8, 2.1)  # needle spins 1.5 turns and settles at -45 deg with overshoot
    ang = 225 + 450 * out_back(spin) if spin < 1 else -45
    compass(c, cx, cy, R * scale, ring, ticks, ang, seg(t, 0.8, 1.0))
    # wordmark reveal (clip grows left->right)
    rv = out_cubic(seg(t, 2.25, 2.95))
    if rv > 0:
        ty = cy + 40
        c.save(); c.rectangle(tx - 10, ty - 140, (wA + wB + 30) * rv, 200); c.clip()
        off = 40 * (1 - rv)
        c.set_source_rgb(*WHITE); c.move_to(tx + off, ty); c.show_text("CAPITAL")
        c.set_source_rgb(*GREEN); c.move_to(tx + wA + off, ty); c.show_text("COMPASS")
        c.restore()
        ul = out_cubic(seg(t, 2.8, 3.2))
        c.set_source_rgb(*AMBER); c.rectangle(tx + 4, ty + 34, 110 * ul, 7); c.fill()
        ta = seg(t, 3.15, 3.65)
        c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL); c.set_font_size(44)
        c.set_source_rgba(*WHITE, ta); c.move_to(tx + 4, ty + 110 - 12 * (1 - ta)); c.show_text("Trading verstehen. Wie Profis denken.")
    fo = seg(t, 4.45, 5.0)
    if fo > 0: c.set_source_rgba(*NAVY, fo); c.paint()


if __name__ == "__main__":
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_BEST)
    if len(sys.argv) > 1:
        for t in map(float, sys.argv[1:]):
            frame(c, t); s.write_to_png(f"/home/claude/frames/intro_{t:.1f}.png")
        sys.exit()
    out = "/home/claude/render/intro.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out + ".part.mp4"], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)):
        frame(c, i / FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); assert p.wait() == 0; os.rename(out + ".part.mp4", out)
