"""Szenen-Mapping E02 (Referenz-Episode). Eine Zeile pro LONG-Szene: (visuals, lead, tail)."""


def build(F, R, K, B, weight, clean, LONG):
    r = lambda n, *a, **k: F(R("E02_" + n), *a, **k)
    t = clean(LONG[15][2]); i1, i2, i3 = (t.index(s) for s in ("Ein Doppeltop", "Ein Untertassen-Boden", "Eine Flatline"))
    tw = [weight(t[:i1]), weight(t[i1:i2]), weight(t[i2:i3]), weight(t[i3:])]
    return [
        ([r("R01_hook_trendende", focus=(1500, 700), zoom=0.10)], 0.3, 0.4),
        ([F(K("title")), F(K("fahrplan"), 1.6), F(K("source"))], 0.4, 0.5),
        ([r("R02_grundprinzip_drei")], 0.3, 0.5),
        ([F(K("distribution"))], 0.3, 0.5),
        ([r("R03_kopf_schulter")], 0.3, 0.5),
        ([r("R04_doppeltop", focus=(1300, 600))], 0.3, 0.5),
        ([r("R05_untertassen_top")], 0.3, 0.5),
        ([r("R06_umgekehrte_kopf_schulter", focus=(1500, 600))], 0.3, 0.5),
        ([r("R07_doppelboden", focus=(1500, 600))], 0.3, 0.5),
        ([r("R08_untertassen_boden", focus=(1500, 500))], 0.3, 0.5),
        ([r("R09_finger_weg")], 0.3, 0.5),
        ([r("R10_marktphasen")], 0.3, 0.5),
        ([r("R11_checkliste")], 0.3, 0.6),
        ([F(K("errors"))], 0.3, 0.5),
        ([F(R("L18_ideal_vs_real")), F(K("limits"))], 0.3, 0.5),
        ([r("R12_test", tw[0], zoom=0.02), r("R12_test_A", tw[1], zoom=0.02),
          r("R12_test_AB", tw[2], zoom=0.02), r("R12_test_loesung", tw[3], zoom=0.02)], 0.3, 0.8),
        ([F(K("rule")), F(B("endcard"), fixed=20.0, zoom=0.0)], 0.3, 20.3),
    ]


def SHORT_VISUALS(R):
    return [R("E02_S01_parabolisch")] * 6 + [R("E02_R09_finger_weg")]
