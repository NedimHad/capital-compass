"""Texttafeln Video 2 'Trendwende erkennen' -> /home/claude/cards_v2/"""
import math, random, sys
sys.path.insert(0, "/home/claude/gfx")
import cards as K
from cards import base, text, footer, statement, listcard, W, H, NAVY, GREEN, AMBER, WHITE, MUTED, RED, SLATE
import os
K.OUT = "/home/claude/cards_ep/E02_trendwende/"; os.makedirs(K.OUT, exist_ok=True)
GREY = (148/255, 163/255, 184/255)

statement("title", [("Trendwende erkennen", WHITE, 104), ("Die 6 Umkehrmuster, die jeder Trader kennen sollte", GREEN, 56)])
listcard("fahrplan", "Dein Fahrplan", [("1", "Drei Hochmuster: Kopf-Schulter, Doppeltop, Untertassen-Top", RED),
         ("2", "Drei Bodenmuster: umgekehrte Kopf-Schulter, Doppelboden, Untertassen-Boden", GREEN),
         ("3", "Die Psychologie dahinter: wer kauft, wer verkauft", AMBER),
         ("4", "Checkliste, typische Fehler und Grenzen", GREEN)])
statement("source", [("Basis: Clifford Pistolese", WHITE, 60), ("Technical Analysis for the Rest of Us (2006)", MUTED, 44),
          ("Eigene Ergänzungen werden im Video gekennzeichnet.", AMBER, 36)])
listcard("errors", "Drei typische Fehler", [("1", "Zu früh handeln: verkaufen, bevor die rechte Schulter existiert", RED),
         ("2", "Muster überall sehen – wer sucht, der findet", RED),
         ("3", "Den Boden erraten: in fallende Kurse kaufen", RED)])
statement("limits", [("Lehrbuch ≠ Realität", WHITE, 92), ("Kein Muster ist eine Garantie.", RED, 70),
          ("Kleine Positionen – egal wie gut das Muster aussieht.", MUTED, 44)], note="Basis: Pistolese · Trefferquoten nennt das Buch keine")
statement("rule", [("Ein Umkehrmuster ist ein Hinweis,", WHITE, 84), ("kein Beweis.", AMBER, 110),
          ("Bestätigt ist die Wende erst, wenn der neue Trend steht.", MUTED, 44)], kicker="DIE KERNREGEL")

# Distribution / Akkumulation: zwei Gruppen als Partikel
s, c = base()
text(c, "Wer verkauft an wen?", W / 2, 150, 64, WHITE, center=True)
rnd = random.Random(7)
for gx, col, lab in [(480, AMBER, "Gut informiert"), (1440, GREY, "Weniger informiert")]:
    for _ in range(70):
        a = rnd.uniform(0, 2 * math.pi); r = 170 * math.sqrt(rnd.random())
        c.set_source_rgba(*col, 0.85); c.arc(gx + r * math.cos(a), 520 + r * math.sin(a) * 0.8, 9, 0, 2 * math.pi); c.fill()
    text(c, lab, gx, 760, 40, col, center=True)


def arrow(y, x0, x1, col):
    c.set_source_rgb(*col); c.set_line_width(8); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    d = 1 if x1 > x0 else -1
    c.move_to(x1 + d * 10, y); c.line_to(x1 - d * 30, y - 22); c.line_to(x1 - d * 30, y + 22); c.close_path(); c.fill()


arrow(440, 720, 1200, RED); text(c, "Ende eines Anstiegs", W / 2, 400, 30, MUTED, center=True)
arrow(600, 1200, 720, GREEN); text(c, "Ende eines Rückgangs", W / 2, 660, 30, MUTED, center=True)
text(c, "Distribution = Verteilung", 560, 880, 46, RED, center=True)
text(c, "Akkumulation = Ansammlung", 1360, 880, 46, GREEN, center=True)
text(c, "Aktien wandern von informiert zu uninformiert – und zurück.", W / 2, 960, 30, MUTED, False, center=True)
footer(c, "Basis: Pistolese"); K.save(s, "distribution")
print("cards v2 ok")
