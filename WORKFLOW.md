# Capital Compass – täglicher Produktionslauf

Dieses Dokument ist die vollständige Anleitung für den täglichen Lauf (9:30 Uhr, Europe/Berlin).
Jeder Lauf startet ohne Vorwissen. Alles Nötige steht hier, in `plan.json`, `notes/episoden.md` und `episodes/E02_trendwende/` (Referenz-Episode).

## Feste Parameter
- Kanal: Capital Compass, @CapitalCompass_DE, deutschsprachig, Zielgruppe Einsteiger bis Fortgeschrittene in DACH.
- Stimme: ElevenLabs-Klon „Ned“, voice_id `rR24NFW5F8hhHO1jHXzz`, Modell `eleven_v4`, `generations_count` = 1 (ein Take, Credit-Budget: Creator-Plan 130.300 Credits/Monat).
- Formate pro Episode: 1 Langformat (8–11 Min.) + 1 Short (20–35 s).
- Inhalt: **niemals Autor, Buch oder „laut Quelle“ erwähnen.** Alles als allgemeines Trading-Wissen in eigenen Worten.
  Keine Sätze oder Beispiele aus Vorlagen übernehmen, eigene hypothetische Charts. Keine erfundenen Zahlen, keine Trefferquoten,
  keine Kaufempfehlungen. Am Ende immer: „Kein Video hier ist Anlageberatung.“ Charts tragen den Hinweis „Hypothetisches Beispiel“.
- Ton: ruhig, klar, Lehrer-Stil, Du-Form, kurze Sätze. Pausen im Sprechtext mit „...“.

## Ablauf

### 0. Repo und Engine
1. Repo mit Schreibzugriff einbinden (add_repo, access "push") und nach `/home/claude/cc` klonen.
2. `bash /home/claude/cc/engine/setup.sh`

### 1. Episode wählen
- `plan.json` lesen. Zuerst eine Episode mit Status `audio_erzeugt` fertigstellen (Takes über die gespeicherten Session-IDs holen, **keine neue Vertonung**), danach die erste mit Status `offen`.
- Gibt es keine offene Episode mehr: Nutzer per SendUserMessage informieren („Episodenplan leer – bitte neues Buch oder Themenliste ins Repo legen“) und beenden.

### 2. Recherche (Viralität)
Für das Episodenthema mit WebSearch (mehrere Suchen, `extended` für Aktuelles):
- aktuelle Markt-/Trading-Themen der Woche in DACH, an die der Hook andocken kann (nur verifizierte Fakten, mit Quelle),
- häufig gesuchte Formulierungen zum Thema auf YouTube/Google (Titel-Keywords),
- passende Hashtags (deutsch + 1–2 englische), Titelmuster erfolgreicher Trading-Kanäle.
Ergebnis kurz in `episodes/<EP>/research.md` mit Quellen-Links festhalten.

### 3. Skript schreiben – `episodes/<EP>/script.py`
Format wie in der Referenz-Episode:
- `LONG = [(szene, kapitel_oder_None, sprechtext, visual_notiz, overlay), ...]` – 14–17 Szenen, gesamt 8.500–10.500 Zeichen Sprechtext.
  - Szene 1 = Hook (≤ 15 s Sprechzeit, Kapitel „…“ gesetzt), danach Fahrplan, dann Inhalte, Checkliste, Fehler, Grenzen, Quiz, Fazit mit Call-to-Action und Disclaimer.
  - Jedes Kapitel ≥ 10 s, mindestens 6 Kapitel. Keine Tags wie [Buch].
- `SHORT = [(sprechtext, headline, visual_notiz), ...]` – 6–8 Beats, gesamt ≤ 450 Zeichen. Erster Beat = Pattern-Interrupt. Letzter Beat = Loop/Merksatz.
- `TITLE_LONG`, `TITLE_SHORT` (je 3 Varianten, ≤ 70 Zeichen, Keyword vorne), `THUMB` (top/bottom je 1–2 Wörter, img, accent, badge).

### 4. Grafiken – `charts.py`, `cards.py`, `scenes.py`
- `charts.py`: matplotlib mit `from brand import *` (siehe Referenz). Dateinamen mit Episodenpräfix speichern (`save(fig, "E03_R01_….png")`).
  Pro Inhaltsszene eine Grafik. Zusätzlich 1–3 **quadratische** Short-Grafiken (`figsize=(10.8,10.8)`).
- `cards.py`: Texttafeln über `cards.statement` / `cards.listcard`, `K.OUT = "/home/claude/cards_ep/<EP>/"` (mind. title, fahrplan, errors, limits, rule).
- `scenes.py`: `build(F, R, K, B, weight, clean, LONG)` → genau eine Zeile pro LONG-Szene; letzte Szene endet mit `F(B("endcard"), fixed=20.0, zoom=0.0)` und tail 20.3.
  `SHORT_VISUALS(R)` → ein Bildpfad pro SHORT-Beat.
- Ausführen: `python3 episodes/<EP>/charts.py`, `python3 episodes/<EP>/cards.py`.
- Kontaktbogen der Grafiken bauen und mit Read ansehen. Überlappende Beschriftungen korrigieren (max. 2 Korrekturrunden).

### 5. Sprechtexte
- `python3 /home/claude/gfx/episode_long.py episodes/<EP> parts` → `vo/Teil_k.txt` (Teile ≤ 3.800 Zeichen)
- `python3 /home/claude/gfx/episode_short.py episodes/<EP> text` → `vo/short.txt`

### 6. Vertonung (kostet Credits – jeden Aufruf genau einmal)
- Erster Aufruf `creative_generate_speech` ohne flow_id (erstellt den Flow), alle weiteren mit derselben flow_id.
  Ein Aufruf je `Teil_k.txt` und einer für `short.txt`. prompt = Dateiinhalt unverändert.
- **Nie** einen Generierungsaufruf wiederholen, auch nicht bei Fehlern.
- Sofort danach `plan.json` aktualisieren: Status `audio_erzeugt`, `flow_id`, Session-IDs je Teil und Short, und committen/pushen
  (so kann ein Folgelauf ohne neue Credits weitermachen).
- Mit `creative_get_flow_run_status` warten, bis alles fertig ist (Abstand laut `poll_after_seconds`).

### 7. Download
- Ein Take je Aufruf (generations_count 1). URLs aus `media[].url` in `/home/claude/runcfg/<EP>.json` schreiben: `{"1":…, "2":…, "3":…, "short":…}`.
- `python3 /home/claude/gfx/fetch_vo.py <EP> /home/claude/runcfg/<EP>.json`
- Scheitert der Download (z. B. 403): einmal mit den `fallback_download_url`s aus `generation_links` (storage.googleapis.com, von Nedim freigegeben) neu versuchen.
  Diese URLs laufen nach ca. 2 Stunden ab, daher direkt vor dem Download frisch mit `creative_get_flow_run_status` holen.
- Scheitert auch das (z. B. 403): Download nicht anders umgehen. Nutzer informieren, Status `audio_erzeugt` lassen, Lauf beenden.
- Ist ein Take offensichtlich fehlerhaft (Länge weicht > 20 % von der Schätzung ab), NICHT neu vertonen, sondern im Bericht melden.

### 8. Render (~4 Min.)
- `python3 /home/claude/gfx/episode_long.py episodes/<EP> all`
- `python3 /home/claude/gfx/episode_short.py episodes/<EP> render`
- `python3 /home/claude/gfx/thumbnail.py episodes/<EP>`
- `Kontrollbild_Kapitel.jpg`, `Kontrollbild_Short.jpg` und das Thumbnail mit Read prüfen. Passt ein Kapitelbild nicht zur Überschrift
  (Szenengrenze falsch gesnappt), betroffene Szene in `scenes.py` korrigieren und `video audio final` erneut laufen lassen.

### 9. YouTube-Texte – `episodes/<EP>/youtube.txt`
- LONG: Titel (beste Variante + 2 Alternativen), Beschreibung (Hook-Satz, 3–5 Lernpunkte, Kapitel aus `Kapitelmarken.txt`,
  Disclaimer, 3 Hashtags oben + bis zu 10 unten), Tags (kommagetrennt, ≤ 500 Zeichen), Vorschlag für angepinnten Kommentar.
- SHORT: Titel ≤ 60 Zeichen mit #shorts, Beschreibung 1–2 Sätze + Hashtags, Verweis aufs Langvideo.
- Keine Nennung von Autor oder Buch.

### 10. Ausliefern
- SendUserFile (`status: proactive`): Long-MP4, Short-MP4, beide Thumbnails, `youtube.txt`, Long-SRT.
- SendUserMessage: Episode, Laufzeit Long/Short, Kapitelzahl, Credits laut Abrechnung, Auffälligkeiten.

### 11. Abschluss
- `plan.json`: Status `fertig`, Datum, flow_id, Laufzeiten. Episodenordner (ohne MP3/MP4/WAV) committen und auf `main` pushen.

## Dateien
- `engine/` – Renderer (Langformat, Short, Thumbnail, Download), Marken-Helfer, Musik/SFX.
- `assets/` – Logo, Wasserzeichen, Intro, Endcard.
- `episodes/E02_trendwende/` – vollständige Referenz-Episode (Skript, Charts, Tafeln, Szenen, Texte).
- `notes/episoden.md` – Inhalte je Episode.
