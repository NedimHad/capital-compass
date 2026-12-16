"""Szenen-Mapping E03. Eine Zeile pro LONG-Szene: (visuals, lead, tail)."""


def build(F, R, K, B, weight, clean, LONG):
    r = lambda n, *a, **k: F(R("E03_" + n), *a, **k)
    t = clean(LONG[15][2]); i1, i2, i3 = (t.index(s) for s in ("Momentum dreht", "Seitwärtsphase.", "Abwärtstrend bestätigt"))
    tw = [weight(t[:i1]), weight(t[i1:i2]), weight(t[i2:i3]), weight(t[i3:])]
    return [
        ([r("R01_hook_200", focus=(1300, 600), zoom=0.10)], 0.3, 0.4),
        ([F(K("title")), F(K("fahrplan"), 1.6)], 0.4, 0.5),
        ([r("R02_fenster")], 0.3, 0.5),
        ([r("R03_rechnung", zoom=0.03)], 0.3, 0.5),
        ([r("R04_laengen", focus=(1500, 600))], 0.3, 0.5),
        ([r("R05_sma_ema")], 0.3, 0.5),
        ([r("R06_signal1")], 0.3, 0.5),
        ([r("R07_signal2")], 0.3, 0.5),
        ([r("R08_signal3")], 0.3, 0.5),
        ([r("R09_signal4")], 0.3, 0.5),
        ([r("R13_orientierung")], 0.3, 0.5),
        ([r("R10_seitwaerts")], 0.3, 0.5),
        ([r("R11_checkliste", zoom=0.02)], 0.3, 0.6),
        ([F(K("errors"))], 0.3, 0.5),
        ([F(K("limits"))], 0.3, 0.5),
        ([r("R12_test", tw[0], zoom=0.02), r("R12_test_A", tw[1], zoom=0.02),
          r("R12_test_AB", tw[2], zoom=0.02), r("R12_test_loesung", tw[3], zoom=0.02)], 0.3, 0.8),
        ([F(K("rule")), F(B("endcard"), fixed=20.0, zoom=0.0)], 0.3, 20.3),
    ]


def SHORT_VISUALS(R):
    return [R("E03_S01_ueber_linie")] * 3 + [R("E03_S02_durchbruch")] * 2 + [R("E03_R06_signal1")]
