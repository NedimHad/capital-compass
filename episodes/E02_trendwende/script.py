"""Video 2: Trendwende erkennen (long) + Parabolische Kurve (short). Single source for doc, VO text and render plan."""

SHORT = [  # (voice-over line, on-screen headline, visual note)
    ("Dieser Chart sieht perfekt aus. Genau das ist das Problem.", "PERFEKT?", "Steiler, glatter Anstieg, Kamera fährt mit"),
    ("Erst flach, dann steil, dann fast senkrecht.", "FLACH → STEIL → SENKRECHT", "Kurve wird nachgezeichnet, drei Winkelmarken leuchten auf"),
    ("Eine parabolische Kurve zeigt keine Stärke, sondern Spekulation.", "SPEKULATION", "Label „Parabolische Kurve“, Kurve färbt sich bernstein"),
    ("Irgendwann fehlen neue Käufer.", "KEINE KÄUFER MEHR", "Grüne Kaufpartikel unter der Kurve verschwinden"),
    ("Wann genau, kann niemand vorhersagen.", "WANN? ???", "Fragezeichen über der Spitze, Uhr-Symbol"),
    ("Und dann fällt der Kurs oft genauso steil.", "↓", "Kurs kippt und fällt steil, Linie wird rot"),
    ("Senkrecht ist kein Kaufsignal.", "SENKRECHT ≠ KAUFSIGNAL", "Zurück zum Startbild (Loop)"),
]

# Long form: (scene title, chapter marker or None, voice-over with [Buch]/[Ergänzung] tags, visuals, overlays)
LONG = [
    ("Hook", "Warum Trends genau dann am gefährlichsten sind",
     "Die meisten Anleger verlieren ihr Geld nicht mitten im Trend. Sie verlieren es an seinem Ende. ... Sie kaufen, wenn ein Kurs schon monatelang gestiegen ist. Und sie halten fest, wenn er längst kippt. ... Dabei kündigt sich eine Trendwende im Chart oft an. Mit Mustern, die man lernen kann.",
     "Langer Aufwärtstrend, Kopf-Schulter-Formation entsteht, Kurs kippt (Grafik R01).", "„Das Ende eines Trends“"),
    ("Fahrplan", None,
     "In diesem Video lernst du die sechs wichtigsten Umkehrformationen. Drei, die ein Hoch ankündigen. Drei, die einen Boden ankündigen. ... Und du lernst die Psychologie dahinter: Wer kauft, wer verkauft, und warum. ... Grundlage ist wieder das Buch Technical Analysis for the Rest of Us von Clifford Pistolese. Wo ich eigene Erklärungen ergänze, sage ich dir das.",
     "Titeltafel, Fahrplan mit vier Stationen, Quellentafel.", "„3 Hochs · 3 Böden · Psychologie · Checkliste“"),
    ("Das Grundprinzip", "Das Grundprinzip: Wann ein Trend wirklich gilt",
     "Bevor wir über Wendepunkte sprechen, brauchen wir eine klare Definition von Trend. ... [Buch] Ein Aufwärtstrend besteht aus steigenden Tiefs. Wenn das zweite Tief höher liegt als das erste, ist der Trend vorläufig. Bestätigt ist er erst beim dritten. Für Abwärtstrends gilt dasselbe mit fallenden Hochs. ... Diese Regel ist der Schlüssel für dieses ganze Video. Denn bei jeder Umkehrformation gilt am Ende dieselbe Frage: Ist der neue Trend schon bestätigt, oder hoffe ich das nur?",
     "Drei steigende Tiefs, Zähler 1-2-3; gespiegelt drei fallende Hochs (R02).", "„2 = vorläufig · 3 = bestätigt“"),
    ("Warum Trends kippen", None,
     "Warum kippt ein Trend überhaupt? [Buch] Pistolese erklärt es mit Angebot und Nachfrage, aber auch mit Wissen. Am Ende eines langen Anstiegs erkennen gut informierte Anleger, dass eine Aktie zu teuer geworden ist. Sie verkaufen an weniger informierte Käufer. Das nennt man Distribution, also Verteilung. ... Am Ende eines langen Rückgangs passiert das Gegenteil. Informierte Anleger halten die Aktie für unterbewertet und kaufen alles, was angeboten wird. Das nennt man Akkumulation, also Ansammlung. ... Die Muster, die wir uns jetzt ansehen, sind die Spuren dieser Übergabe im Chart.",
     "Zwei Gruppen als Partikel: informiert (bernstein) und uninformiert (grau), Aktien wandern zwischen ihnen (Tafel).", "„Distribution = Verteilung“ · „Akkumulation = Ansammlung“"),
    ("Kopf-Schulter", "Kopf-Schulter-Formation",
     "Beginnen wir mit dem bekanntesten Hochmuster: der Kopf-Schulter-Formation, englisch Head and Shoulders. ... [Buch] Sie entsteht am Ende eines langen Anstiegs, wenn eine Aktie stark überbewertet ist. Erst ein Hoch, die linke Schulter. Dann ein höheres Hoch, der Kopf. Dann wieder ein niedrigeres Hoch, die rechte Schulter. ... Laut Autor gilt: Je länger das Muster braucht und je größer es ist, desto weiter fällt der Kurs danach wahrscheinlich. ... Wichtig ist sein Hinweis zur Praxis: Verkaufen, wenn sich ab der rechten Schulter ein Abwärtstrend gebildet und bestätigt hat. Also wieder unsere Regel: fallende Hochs, gezählt bis drei. ... Und echte Muster sind selten symmetrisch. Eine Schulter kann höher liegen, es kann auf einer Seite sogar zwei Schultern geben. Solange der Kopf auf jeder Seite mindestens eine Schulter hat, gilt das Muster. ... [Ergänzung] In vielen anderen Büchern wirst du zusätzlich die sogenannte Nackenlinie finden, eine Linie durch die Tiefs zwischen Schultern und Kopf. Viele Trader werten ihren Bruch als Signal. Pistolese arbeitet stattdessen mit der Trendbestätigung.",
     "Kopf-Schulter mit Beschriftung, dann asymmetrische Variante (R03).", "„Links · Kopf · Rechts“ · „Signal: bestätigter Abwärtstrend“"),
    ("Doppeltop", "Doppeltop",
     "Das zweite Hochmuster ist das Doppeltop, englisch Double Top. Zwei Hochs auf etwa gleicher Höhe. ... [Buch] Die Psychologie dahinter ist einfach: Wer beim ersten Hoch nicht verkauft hat, will die Chance beim zweiten Mal nicht noch einmal verpassen. Also wird verkauft, sobald der Kurs wieder dort ankommt. ... Ein Doppeltop kann sich in wenigen Wochen bilden oder über mehr als ein Jahr. Das zweite Hoch liegt manchmal etwas darüber oder darunter, selten entsteht sogar ein drittes. ... Pistolese erwartet danach oft einen deutlichen Rückgang, unabhängig vom Abstand der beiden Hochs. Sein Rat: Nach einem Doppeltop nicht kaufen. Und wer die Aktie besitzt, verkauft, wenn sich ab dem zweiten Hoch ein Abwärtstrend bestätigt hat. [Ergänzung] Das Buch nennt hier keine Wahrscheinlichkeiten. Nimm es als Warnsignal, nicht als Gewissheit.",
     "Doppeltop mit Markierung Top 1/Top 2 und fallenden Hochs danach (R04).", "„Zweite Chance zum Verkaufen“"),
    ("Untertassen-Top", "Untertassen-Top",
     "Das dritte Hochmuster ist leiser: das Untertassen-Top, englisch Rounding Top. [Buch] Hier wird ein Aufwärtstrend ganz allmählich in einen Abwärtstrend umgebogen. Der Chart sieht aus wie eine umgedrehte Untertasse. ... In der Mitte liegt die Distributionsphase. Gut informierte Anleger verkaufen Stück für Stück an weniger informierte. Die Nachfrage lässt nach, und der Kurs beginnt langsam zu sinken. ... Das Tückische: Es gibt keinen dramatischen Moment. Deshalb bemerken viele den Wechsel zu spät. Das Signal ist auch hier der bestätigte Abwärtstrend. Und auch dieses Muster kann unregelmäßig aussehen, mit Zacken und Beulen statt einer glatten Kurve.",
     "Untertassen-Top mit Bereichen Aufwärtstrend · Distribution · Abwärtstrend (R05).", "„Distribution: leise Übergabe“"),
    ("Umgekehrte Kopf-Schulter", "Umgekehrte Kopf-Schulter",
     "Jetzt drehen wir den Spieß um. Die erste Bodenformation ist die umgekehrte Kopf-Schulter-Formation, englisch Inverse Head and Shoulders. ... [Buch] Sie entsteht nach einem langen Kursrückgang, und Pistolese beschreibt sie als dreistufigen Prozess. In der ersten Schulter verkaufen einige Aktionäre, weil sie der lange Rückgang zermürbt hat. Beim Kopf verkaufen viele in Panik, weil der Kurs so tief steht wie lange nicht. Und in der zweiten Schulter geben die letzten Zweifler auf. Sie verkaufen an gut informierte Käufer, die eine Erholung erwarten. ... Damit ist die Bühne für einen großen Anstieg bereit. Das Kaufsignal ist laut Autor der Ausbruch nach oben mit steigendem Volumen. ... Wenn du unser Video über Volumen gesehen hast, erkennst du das Prinzip wieder: Ein Anstieg braucht Käufer.",
     "Umgekehrte Kopf-Schulter mit drei Phasen-Labels und Volumenbalken beim Ausbruch (R06).", "„Zermürbung · Panik · Aufgabe“ · „Signal: Ausbruch mit Volumen“"),
    ("Doppelboden", "Doppelboden",
     "Die zweite Bodenformation ist der Doppelboden, englisch Double Bottom. ... [Buch] Beim ersten Tief erschrecken viele Aktionäre über die niedrigsten Kurse seit langer Zeit, einige verkaufen. Die folgende Erholung stößt auf Widerstand, weil es noch viele schlechte Nachrichten über das Unternehmen gibt. ... Fällt der Kurs zurück auf das alte Tief, verkaufen noch mehr in Panik. Gleichzeitig hören gut informierte Anleger, dass die Firma vor einer Erholung steht, und halten den Preis für ein Schnäppchen. ... Wenn der Verkaufsdruck erschöpft ist, bricht der Kurs über den Widerstand aus, und zwar mit steigendem Volumen. Das ist das Kaufsignal.",
     "Doppelboden mit Bottom 1/Bottom 2, Widerstandslinie, Ausbruch mit Volumen (R07).", "„Verkaufsdruck erschöpft“"),
    ("Untertassen-Boden", "Untertassen-Boden",
     "Die dritte Bodenformation ist der Untertassen-Boden, englisch Rounding Bottom. [Buch] Zuerst ein langsamer, abdriftender Abwärtstrend. Die Geduld vieler Aktionäre ist erschöpft, immer mehr fürchten, dass das Unternehmen seine Probleme nicht löst. ... Am Boden liegt die Akkumulationsphase. Kenner halten die Aktie für stark unterbewertet und kaufen alles, was angeboten wird. Das Angebot wird knapper, die Dynamik dreht nach oben. ... Laut Pistolese ist das eine sehr gute Gelegenheit für große Kursgewinne. Kaufen solltest du aber erst, wenn sich der Aufwärtstrend gebildet und bestätigt hat.",
     "Untertassen-Boden mit Bereichen Abwärtstrend · Akkumulation · Aufwärtstrend (R08).", "„Akkumulation: Kenner sammeln ein“"),
    ("Finger weg", "Drei Charts, bei denen du die Finger lässt",
     "Zum Schluss der Muster noch drei Chartbilder, bei denen Pistolese zur Vorsicht rät. ... [Buch] Erstens die Flatline: Der Kurs bewegt sich kaum. Käufer und Verkäufer sind sich einig, dass der niedrige Preis gerechtfertigt ist. Hier zu kaufen, ist laut Autor meist Zeitverschwendung. ... Zweitens extrem sprunghafte Kurse. Sie bilden keine erkennbaren Muster und sind deshalb besonders riskant. Besser nicht raten. ... Und drittens die parabolische Kurve, ein Kurs, der fast senkrecht steigt. Was es damit auf sich hat, zeige ich dir in unserem Short dazu.",
     "Drei Mini-Charts: Flatline, sprunghaft, parabolisch, jeweils mit rotem Stoppschild (R09).", "„Flatline · Chaos · Senkrecht“"),
    ("Das große Bild", "Das große Bild: Marktphasen",
     "Diese Muster sind nicht nur für einzelne Aktien nützlich. [Buch] Pistolese unterscheidet drei Marktphasen: Bullenmarkt, Bärenmarkt und Seitwärtsmarkt. Seine Empfehlung: Achte auch beim Gesamtmarkt auf Bodenformationen und beginnende Aufwärtstrends. Dann ist Zeit für einen offensiveren Stil. Zeigen sich Topformationen und beginnende Abwärtstrends, wird es Zeit, vorsichtiger zu werden. ... Sein Kernpunkt: Wer stur bei einem Stil bleibt, egal in welcher Phase, schneidet laut Autor oft schlechter ab. Flexibilität ist der Schlüssel.",
     "Drei Marktphasen als Kacheln (Bulle · Seitwärts · Bär) mit jeweils passendem Stil (R10).", "„Bodenmuster → offensiver · Topmuster → vorsichtiger“"),
    ("Checkliste", "Die Trendwende-Checkliste",
     "Hier ist deine Checkliste für jede mögliche Trendwende. ... Erstens: Gab es vorher einen langen Trend? Ein Umkehrmuster braucht etwas, das es umkehren kann. ... Zweitens: Ist das Muster vollständig, oder rätst du noch? ... Drittens: Ist der neue Trend bestätigt, mit dem dritten Hoch oder Tief? ... Viertens: Kommt beim Ausbruch nach oben Volumen dazu? ... Und fünftens, eine Ergänzung von mir: Wo steigst du aus, wenn das Muster scheitert, und wie groß ist deine Position?",
     "Animierte Checkliste mit fünf Punkten, Punkt 5 in Bernstein (R11).", "Fünf Punkte · „Screenshot machen“"),
    ("Typische Fehler", "Drei typische Fehler",
     "Drei Fehler sehe ich bei Umkehrmustern immer wieder. ... Erstens: zu früh handeln. Man sieht eine linke Schulter und einen Kopf und verkauft schon, bevor die rechte Schulter überhaupt existiert. ... Zweitens: Muster überall sehen. [Ergänzung] Wer ein Muster sucht, findet es auch. Deshalb ist die Bestätigung so wichtig. ... Drittens: den Boden erraten. [Buch] Pistolese warnt deutlich: Niemand kann vorhersagen, wo ein Abwärtstrend endet. Wer in fallende Kurse kauft, verliert meistens. Warte auf das Bodenmuster und den bestätigten Aufwärtstrend.",
     "Drei Fehler-Karten mit Mini-Charts (Tafel).", "„Zu früh · Überall · Boden raten“"),
    ("Grenzen", "Grenzen der Methode",
     "Und wie immer gehört Ehrlichkeit dazu. [Buch] Die Charts im Buch sind idealisiert, das sagt der Autor selbst. Echte Muster zu erkennen, braucht Übung. ... [Ergänzung] Das Buch nennt keine Trefferquoten. Jedes dieser Muster kann scheitern. ... [Buch] Pistolese rät deshalb, in eine einzelne Aktie nur einen kleinen Teil des Vermögens zu investieren, egal wie gut das Muster aussieht.",
     "Ideal vs. realistisch, danach Tafel „Kein Muster ist eine Garantie“ (Tafel).", "„Lehrbuch ≠ Realität“"),
    ("Test", "Teste dich selbst",
     "Kurzer Test. Drei Charts. Pausiere, wenn du mehr Zeit brauchst. ... Chart A: Zwei Hochs auf gleicher Höhe nach langem Anstieg, danach fallende Hochs. ... Ein Doppeltop. Warnsignal. ... Chart B: Ein langsamer Rückgang, eine flache Bodenphase, dann steigende Tiefs. ... Ein Untertassen-Boden. Kaufen erst nach bestätigtem Aufwärtstrend. ... Chart C: Ein Kurs, der sich monatelang kaum bewegt. ... Eine Flatline. Finger weg.",
     "Drei Mini-Charts mit Countdown, dann Auflösung (R12).", "„A, B oder C?“"),
    ("Fazit", "Fazit",
     "Wenn du dir eins merkst, dann das: Ein Umkehrmuster ist ein Hinweis, kein Beweis. Bestätigt ist eine Trendwende erst, wenn der neue Trend steht. ... Schreib mir in die Kommentare, welches Muster du am häufigsten siehst. Und wenn du wissen willst, wie das Volumen echte Ausbrüche verrät, schau dir unser Video dazu an. ... Kein Video hier ist Anlageberatung. Es geht darum, wie professionelle Trader denken. Bis zum nächsten Mal.",
     "Kernregel als Tafel, Endcard.", "„Hinweis ≠ Beweis“"),
]

TITLE_LONG = [
    "Trendwende erkennen: Die 6 Umkehrmuster, die jeder Trader kennen muss",
    "Kopf-Schulter, Doppeltop & Co. – so kündigt sich eine Trendwende an",
    "Warum die meisten am Ende eines Trends verlieren (und wie du es vermeidest)",
    "Umkehrformationen erklärt: Hochs und Böden im Chart erkennen",
]
TITLE_SHORT = ["Senkrecht ist kein Kaufsignal #trading", "Wenn ein Chart zu perfekt aussieht #trading",
               "Die parabolische Kurve in 20 Sekunden #trading"]


def clean(t):
    import re
    return re.sub(r"\s*\[(Buch|Ergänzung)\]\s*", " ", t).replace("  ", " ").strip()


if __name__ == "__main__":
    import os
    os.makedirs("/home/claude/v2/out", exist_ok=True)
    open("/home/claude/v2/out/Short_Parabolisch_Sprechtext.txt", "w").write("\n\n".join(l for l, _, _ in SHORT) + "\n")
    pars = [clean(s[2]) for s in LONG]
    open("/home/claude/v2/out/Trendwende_voiceover.txt", "w").write("\n\n".join(pars) + "\n")
    parts, cur = [], []
    for i, p in enumerate(pars, 1):
        if cur and sum(len(x) for _, x in cur) + len(p) > 3800: parts.append(cur); cur = []
        cur.append((i, p))
    parts.append(cur)
    for k, pt in enumerate(parts, 1):
        open(f"/home/claude/v2/out/Trendwende_Teil_{k}.txt", "w").write("\n\n".join(p for _, p in pt) + "\n")
        print("Teil", k, "Szenen", pt[0][0], "-", pt[-1][0], "Zeichen", sum(len(p) for _, p in pt))
    words = sum(len(p.split()) for p in pars)
    print("Wörter", words, "≈ min", round(words / 130, 1), "| Short Wörter", sum(len(l.split()) for l, _, _ in SHORT))

THUMB = {"top": "TRENDWENDE", "bottom": "ERKENNEN", "img": "E02_R01_hook_trendende", "accent": "red", "badge": "6 MUSTER", "focus": (0.55, 0.45)}
