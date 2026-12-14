import math
import cairocffi as cairo
from collections import namedtuple
TE = namedtuple('TE', 'x_bearing y_bearing width height x_advance y_advance')

NAVY = (11/255, 18/255, 32/255); NAVY2 = (17/255, 27/255, 46/255)
GREEN = (34/255, 197/255, 94/255); AMBER = (245/255, 183/255, 0)
WHITE = (248/255, 250/255, 252/255); MUTED = (148/255, 163/255, 184/255); SLATE = (71/255, 85/255, 105/255)
OUT = "/home/claude/out/"


def compass(c, cx, cy, R, ring=WHITE, ticks=True):
    lw = R * 0.06
    c.set_line_width(lw); c.set_source_rgb(*ring); c.arc(cx, cy, R, 0, 2 * math.pi); c.stroke()
    if ticks:
        r2 = R * 0.84
        c.set_line_width(R * 0.025); c.set_source_rgba(*MUTED, 0.8); c.arc(cx, cy, r2, 0, 2 * math.pi); c.stroke()
        for k in range(36):
            ang = k * math.pi / 18; major = k % 9 == 0; L = R * (0.16 if major else 0.08)
            c.set_line_width(R * (0.05 if major else 0.022)); c.set_source_rgba(*ring, 1 if major else 0.55)
            c.move_to(cx + r2 * math.cos(ang), cy + r2 * math.sin(ang))
            c.line_to(cx + (r2 - L) * math.cos(ang), cy + (r2 - L) * math.sin(ang)); c.stroke()
    th = -math.radians(45); ux, uy = math.cos(th), math.sin(th); px, py = -uy, ux
    Ln, wd = R * 0.70, R * 0.17
    for sign, col in ((1, GREEN), (-1, SLATE)):
        c.move_to(cx + sign * ux * Ln, cy + sign * uy * Ln)
        c.line_to(cx + px * wd, cy + py * wd); c.line_to(cx - px * wd, cy - py * wd); c.close_path()
        c.set_source_rgb(*col); c.fill()
    c.set_source_rgb(*ring); c.arc(cx, cy, R * 0.13, 0, 2 * math.pi); c.fill()
    c.set_source_rgb(*NAVY); c.arc(cx, cy, R * 0.06, 0, 2 * math.pi); c.fill()


def surface(w, h, transparent):
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32 if transparent else cairo.FORMAT_RGB24, w, h)
    c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_BEST)
    return s, c


def bg(c, w, h):
    g = cairo.RadialGradient(w / 2, h / 2, 0, w / 2, h / 2, w * 0.75)
    g.add_color_stop_rgb(0, *NAVY2); g.add_color_stop_rgb(1, *NAVY); c.set_source(g); c.paint()


# 1) Profile picture 800x800 (YouTube crops to a circle -> keep icon inside ~60%)
s, c = surface(800, 800, False); bg(c, 800, 800)
compass(c, 400, 400, 285)
s.write_to_png(OUT + "logo_profilbild_800.png")

# 2) Horizontal logo, transparent + on navy
def horizontal(name, transparent, text_col):
    w, h = 2980, 600
    s, c = surface(w, h, transparent)
    if not transparent: bg(c, w, h)
    R = 210; cx, cy = 300, h / 2
    compass(c, cx, cy, R, ring=text_col)
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(230)
    tx = cx + R + 110
    c.set_source_rgb(*text_col); c.move_to(tx, cy + 82); c.show_text("CAPITAL")
    adv = TE(*c.text_extents("CAPITAL ")).x_advance
    c.set_source_rgb(*GREEN); c.move_to(tx + adv, cy + 82); c.show_text("COMPASS")
    end = tx + adv + TE(*c.text_extents("COMPASS")).x_advance
    c.set_source_rgb(*AMBER); c.rectangle(tx + 6, cy + 130, 200, 14); c.fill()
    s.write_to_png(OUT + name)
    return end

end = horizontal("logo_horizontal_navy.png", False, WHITE)
horizontal("logo_horizontal_transparent_hell.png", True, WHITE)
horizontal("logo_horizontal_transparent_dunkel.png", True, NAVY)
print("wordmark end x", end)

# 3) Video watermark 150x150, transparent, no fine ticks (too small)
s, c = surface(300, 300, True)
c.set_source_rgba(*NAVY, 0.85); c.arc(150, 150, 146, 0, 2 * math.pi); c.fill()
compass(c, 150, 150, 112, ticks=False)
big = s
s2, c2 = surface(150, 150, True); c2.scale(0.5, 0.5); c2.set_source_surface(big); c2.paint()
s2.write_to_png(OUT + "logo_wasserzeichen_150.png")
