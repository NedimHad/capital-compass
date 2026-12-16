"""Texttafeln E03 'Gleitende Durchschnitte' -> /home/claude/cards_ep/E03_gleitende_durchschnitte/"""
import sys, os
sys.path.insert(0, "/home/claude/gfx")
import cards as K
from cards import statement, listcard, GREEN, AMBER, WHITE, MUTED, RED
K.OUT = "/home/claude/cards_ep/E03_gleitende_durchschnitte/"; os.makedirs(K.OUT, exist_ok=True)

statement("title", [("Gleitende Durchschnitte", WHITE, 104), ("Die Linie, die Trends sichtbar macht", GREEN, 56)])
listcard("fahrplan", "Dein Fahrplan", [("1", "Wie die Linie entsteht – und warum sie hinterherläuft", GREEN),
         ("2", "Die richtige Länge: 20, 50 oder 200 Tage · SMA oder EMA", AMBER),
         ("3", "Die vier Signale zwischen Kurs und Linie", GREEN),
         ("4", "Seitwärts-Falle, Checkliste, Fehler und Test", RED)])
listcard("errors", "Drei typische Fehler", [("1", "Jedes Kreuzen blind handeln – auch seitwärts", RED),
         ("2", "Die Länge biegen, bis sie zur Meinung passt", RED),
         ("3", "Vergessen, dass die Linie hinterherläuft", RED)])
statement("limits", [("Werkzeug, kein Orakel", WHITE, 92), ("Kein Signal ist eine Garantie.", RED, 70),
          ("Verzögerung ist der Preis für die Ruhe im Chart.", MUTED, 44)])
statement("rule", [("Die Linie zeigt, ob ein Trend lebt –", WHITE, 80), ("Richtung + Volumen", AMBER, 110),
          ("Ein Signal ist ein Hinweis, kein Beweis.", MUTED, 44)], kicker="DIE KERNREGEL")
print("cards E03 ok")
