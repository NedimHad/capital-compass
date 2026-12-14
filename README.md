# Capital Compass – Produktionspipeline

Täglicher Lauf (9:30 Uhr): ein Langformat + ein Short pro Episode, inklusive Thumbnail, Untertiteln, Kapitelmarken und YouTube-Texten.
Anleitung für den Lauf: **WORKFLOW.md**. Fortschritt: **plan.json**. Inhalte: **notes/episoden.md**.

Repository for YouTube Channel Capital Compass.

Manuell rendern (wenn die MP3s schon vorliegen):
    bash engine/setup.sh
    python3 episodes/<EP>/charts.py && python3 episodes/<EP>/cards.py
    python3 /home/claude/gfx/episode_long.py episodes/<EP> all
    python3 /home/claude/gfx/episode_short.py episodes/<EP> render
    python3 /home/claude/gfx/thumbnail.py episodes/<EP>
