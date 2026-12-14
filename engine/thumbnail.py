"""Capital Compass – Thumbnail 1280x720 im Kanal-Design.

python3 thumbnail.py <EP_DIR>
script.py: THUMB = {"top": "TRENDWENDE", "bottom": "ERKENNEN", "img": "<chart-name ohne .png in /home/claude/out>",
                    "accent": "red"|"green"|"amber", "badge": "6 MUSTER" (optional), "focus": (x, y) optional (0..1)}
Erzeugt deliver/<EP>/<EP>_Thumbnail.png (Long) und <EP>_Thumbnail_Short.png (1080x1920, optional Short-Cover).
"""
import sys, os, importlib.util
import cairocffi as cairo
from collections import namedtuple
EP_DIR = os.path.abspath(sys.argv[1]); EP = os.path.basename(EP_DIR.rstrip("/"))
OUT = "/home/claude/out/"; DELIVER = f"/home/claude/deliver/{EP}/"; os.makedirs(DELIVER, exist_ok=True)
TE = namedtuple('TE', 'x_bearing y_bearing width height x_advance y_advance')
NAVY = (11/255, 18/255, 32/255); WHITE = (248/255, 250/255, 252/255)
ACC = {"red": (239/255, 68/255, 68/255), "green": (34/255, 197/255, 94/255), "amber": (245/255, 183/255, 0)}

spec = importlib.util.spec_from_file_location("s", EP_DIR + "/script.py"); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
T = S.THUMB; acc = ACC[T.get("accent", "amber")]


def font(c, size): c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)


def fit(c, s, maxw, size):
    while size > 40:
        font(c, size)
        if TE(*c.text_extents(s)).width <= maxw: break
        size -= 4
    return size


def outlined(c, s, x, y, size, col):
    font(c, size); c.move_to(x, y); c.text_path(s)
    c.set_source_rgb(0, 0, 0); c.set_line_width(size * 0.09); c.stroke_preserve(); c.set_source_rgb(*col); c.fill()


def make(w, h, vertical=False):
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h); c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_BEST)
    c.set_source_rgb(*NAVY); c.paint()
    img = cairo.ImageSurface.create_from_png(OUT + T["img"] + ".png"); iw, ih = img.get_width(), img.get_height()
    fx, fy = T.get("focus", (0.62, 0.5))
    if vertical: box = (0, h * 0.38, w, h * 0.62)
    else: box = (w * 0.42, 0, w * 0.58, h)
    bx, by, bw, bh = box; sc = max(bw / iw, bh / ih) * 1.35
    c.save(); c.rectangle(*box); c.clip(); c.translate(bx + bw / 2, by + bh / 2); c.scale(sc, sc); c.translate(-fx * iw, -fy * ih)
    c.set_source_surface(img, 0, 0); c.paint(); c.restore()
    # Verlauf vom Text in das Bild
    c.set_source_rgba(*NAVY, 0.25); c.rectangle(*box); c.fill()
    g = cairo.LinearGradient(bx, by, bx + (0 if vertical else bw * 0.55), by + (bh * 0.30 if vertical else 0))
    g.add_color_stop_rgba(0, *NAVY, 1); g.add_color_stop_rgba(0.45, *NAVY, 0.85); g.add_color_stop_rgba(1, *NAVY, 0)
    c.set_source(g); c.rectangle(*box); c.fill()
    # Text
    if vertical:
        x, maxw, y1 = 60, w - 120, 330
    else:
        x, maxw, y1 = 48, w * 0.60, 300
    s1 = fit(c, T["top"], maxw, 150 if not vertical else 170); s2 = fit(c, T["bottom"], maxw, 150 if not vertical else 170)
    outlined(c, T["top"], x, y1, s1, WHITE); outlined(c, T["bottom"], x, y1 + s2 * 1.08, s2, acc)
    c.set_source_rgb(*acc); c.rectangle(x, y1 + s2 * 1.08 + 30, 180, 14); c.fill()
    if T.get("badge"):
        font(c, 44); e = TE(*c.text_extents(T["badge"])); pad = 18; bx0, by0 = x, (h - 120 if not vertical else 120)
        c.set_source_rgb(*acc); c.rectangle(bx0, by0 - e.height - pad, e.width + 2 * pad, e.height + 2 * pad); c.fill()
        c.set_source_rgb(*NAVY); c.move_to(bx0 + pad - e.x_bearing, by0); c.show_text(T["badge"])
    logo = cairo.ImageSurface.create_from_png(OUT + "logo_wasserzeichen_150.png")
    c.save(); c.translate(w - 130, h - 130 if not vertical else 40); c.scale(0.75, 0.75); c.set_source_surface(logo, 0, 0); c.paint_with_alpha(0.9); c.restore()
    return s


make(1280, 720).write_to_png(DELIVER + f"{EP}_Thumbnail.png")
make(1080, 1920, True).write_to_png(DELIVER + f"{EP}_Thumbnail_Short.png")
print("Thumbnails ok")
