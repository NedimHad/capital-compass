import math, sys
import cairocffi as cairo
from collections import namedtuple
sys.path.insert(0, "/home/claude/gfx")
from logo import compass, NAVY, NAVY2, GREEN, AMBER, WHITE, MUTED, SLATE
RED = (239/255, 68/255, 68/255); GRID = (30/255, 41/255, 59/255)
TE = namedtuple('TE', 'x_bearing y_bearing width height x_advance y_advance')
W, H = 1920, 1080
OUT = "/home/claude/cards/"


def base():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s); c.set_antialias(cairo.ANTIALIAS_BEST)
    g = cairo.RadialGradient(W / 2, H / 2, 0, W / 2, H / 2, 1200)
    g.add_color_stop_rgb(0, *NAVY2); g.add_color_stop_rgb(1, *NAVY); c.set_source(g); c.paint()
    c.set_line_width(1); c.set_source_rgba(*GRID, 0.5)
    for x in range(0, W, 80): c.move_to(x, 0); c.line_to(x, H)
    for y in range(0, H, 80): c.move_to(0, y); c.line_to(W, y)
    c.stroke()
    return s, c


def font(c, size, bold=True):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)


def text(c, s, x, y, size, col, bold=True, center=False):
    font(c, size, bold); e = TE(*c.text_extents(s))
    if center: x = x - e.width / 2 - e.x_bearing
    c.set_source_rgb(*col); c.move_to(x, y); c.show_text(s); return e


def wrap(c, s, size, maxw, bold=True):
    font(c, size, bold); words = s.split(); lines = []; cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if TE(*c.text_extents(t)).width > maxw and cur: lines.append(cur); cur = w
        else: cur = t
    lines.append(cur); return lines


def footer(c, note=None):
    if note: text(c, note, 120, H - 50, 22, MUTED, False)
    text(c, "CAPITAL COMPASS", W - 120 - 230, H - 50, 22, MUTED)


def save(s, name): s.write_to_png(OUT + name + ".png")


def chapter(name, num, title):
    s, c = base()
    compass(c, W / 2, 380, 90)
    text(c, f"TEIL {num}", W / 2, 580, 40, AMBER, center=True)
    text(c, title, W / 2, 680, 84, WHITE, center=True)
    save(s, name)


def statement(name, lines, note=None, kicker=None):
    """lines: list of (text, color, size)"""
    s, c = base()
    blocks = [(wrap(c, t, sz, 1600), col, sz) for t, col, sz in lines]
    total = sum(len(l) * sz * 1.25 for l, _, sz in blocks) + 0.35 * sum(sz for _, _, sz in blocks[1:])
    y = H / 2 - total / 2
    if kicker:
        text(c, kicker, W / 2, y - 40, 30, AMBER, center=True)
    for i, (lns, col, sz) in enumerate(blocks):
        if i: y += sz * 0.35
        for ln in lns:
            y += sz; text(c, ln, W / 2, y, sz, col, center=True); y += sz * 0.25
    footer(c, note); save(s, name)


def listcard(name, title, items, note=None, kicker=None):
    s, c = base()
    if kicker: text(c, kicker, 160, 190, 30, AMBER)
    text(c, title, 160, 270, 64, WHITE)
    y = 420
    for num, t, col in items:
        c.set_source_rgb(*col); c.arc(195, y - 18, 34, 0, 2 * math.pi); c.fill()
        text(c, num, 195, y - 4, 34, NAVY, center=True)
        lns = wrap(c, t, 42, 1450, False)
        for i, ln in enumerate(lns):
            text(c, ln, 260, y + i * 54, 42, WHITE, False)
        y += 86 + 54 * len(lns)
    footer(c, note); save(s, name)


if __name__ == "__main__":
    import os; os.makedirs(OUT, exist_ok=True)
    chapter("kap1", 1, "Das Fundament"); chapter("kap2", 2, "Volumen als Lügendetektor")
    chapter("kap3", 3, "Die Wendung"); chapter("kap4", 4, "Praxis und Grenzen")
    statement("title", [("Echter Ausbruch oder Bullenfalle?", WHITE, 92), ("Das Volumen verrät es dir.", GREEN, 64)])
    listcard("fahrplan", "Dein Fahrplan", [("1", "Das Fundament: Range, Unterstützung, Widerstand", GREEN),
             ("2", "Vier Ausbruchs-Fälle und was das Volumen verrät", GREEN),
             ("3", "Die Wendung: eine Regel, die nur in eine Richtung gilt", AMBER),
             ("4", "Checkliste, typische Fehler und Grenzen", GREEN)])
    statement("source", [("Basis: Clifford Pistolese", WHITE, 60), ("Technical Analysis for the Rest of Us (2006)", MUTED, 44),
              ("Eigene Ergänzungen werden im Video gekennzeichnet.", AMBER, 36)])
    statement("supply", [("Käufer drängender → Kurs steigt", GREEN, 66), ("Verkäufer drängender → Kurs fällt", RED, 66),
              ("Der Chart ist das Protokoll eines Kampfes.", WHITE, 50)], note="Basis: Pistolese, Kap. 1")
    statement("ta_fa", [("Alles Bekannte steckt im Kurs?", WHITE, 68), ("Grundannahme der technischen Analyse – und umstritten.", MUTED, 44),
              ("Was der Chart sicher zeigt: wer gerade die Oberhand hat.", GREEN, 46)], kicker="ERGÄNZUNG")
    statement("rvol", [("Relatives Volumen", AMBER, 80), ("= aktuelles Volumen ÷ durchschnittliches Volumen", WHITE, 50),
              ("2,0 = doppelt so viel Handel wie normal", MUTED, 42)], kicker="ERGÄNZUNG")
    statement("leak", [("Starkes Volumen ohne Nachrichten?", WHITE, 70),
              ("Oft ist etwas passiert, das noch nicht öffentlich ist.", AMBER, 48)], note="Beobachtung des Autors, Kap. 2")
    statement("rule", [("Steigen braucht Käufer.", GREEN, 100), ("Fallen braucht nur fehlende Käufer.", RED, 84)], kicker="DIE KERNREGEL")
    statement("noise", [("Leiser Bruch nach unten", WHITE, 84), ("≠ Entwarnung", RED, 110)])
    listcard("errors", "Drei typische Fehler", [("1", "Nur auf den Kurs schauen, das Volumen ignorieren", RED),
             ("2", "Die Volumenregel umdrehen: leise Brüche nach unten abtun", RED),
             ("3", "Den Boden in einem Abwärtstrend erraten wollen", RED)])
    listcard("limits", "Volumen ist nicht überall gleich verlässlich", [("A", "Aktien: zentrales Volumen, gut auswertbar", GREEN),
             ("K", "Krypto: Handel verteilt auf viele Börsen – ein Chart zeigt nur einen Ausschnitt", AMBER),
             ("F", "Forex: kein zentrales Volumen", RED)], kicker="ERGÄNZUNG")
    statement("practice", [("Keine Regel macht einen Trade sicher.", WHITE, 70),
              ("Erst üben: 30–40 Papier-Trades, jeden Grund notieren.", GREEN, 48)], note="Empfehlung des Autors, Kap. 1 und 5")
    # endcard: leave areas for YouTube end screen elements
    s, c = base()
    compass(c, W / 2, 200, 70)
    text(c, "CAPITAL COMPASS", W / 2, 345, 56, WHITE, center=True)
    c.set_source_rgba(*WHITE, 0.25); c.set_line_width(3); c.set_dash([14, 10])
    c.rectangle(180, 470, 960, 540 * 0.75); c.stroke()
    c.arc(1500, 470 + 202, 170, 0, 2 * math.pi); c.stroke(); c.set_dash([])
    text(c, "Nächstes Video", 180 + 480, 470 + 215, 44, MUTED, center=True)
    text(c, "Abonnieren", 1500, 470 + 215, 40, MUTED, center=True)
    text(c, "Keine Anlageberatung. Nur zu Bildungszwecken.", W / 2, H - 50, 24, MUTED, False, center=True)
    save(s, "endcard")
    print("cards ok")
