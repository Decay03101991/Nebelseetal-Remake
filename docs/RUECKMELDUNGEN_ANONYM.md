# Anonyme Rueckmeldungen aus Tests (nicht veroeffentlichen)

**Regel:** Wer das Spiel testet, wird hier **ohne Namen** gefuehrt. Kein Name, keine Rolle, kein Ort -
nur das, was am Spiel auffaellt. Diese Datei geht nicht in Release-Notizen, nicht in die README und
nicht in eine Veroeffentlichung; sie bleibt im Projekt.

## Rueckmeldung 1 — 01.12.2026 (Testerin, anonym)

Daniel hat die Rueckmeldung am 01.12.2026 im Chat weitergegeben, woertlich:

> „Von der Menuepunkten bin ich gut durchgekommen, habe auch recht schnell verstanden, worum es geht.
> In der Landschaft selbst finde ich sind die Bilder recht verpixelt, vielleicht koennte man da noch an
> den Graphiken etwas nachbessern, hochaufloesbarere Grafiken oder an der Scalierung etwas verbessen?
> Und fuer mich war es nervig, dass die Landschaft immer gescrollt werden, wenn ich eine Kachel
> veraendern wollte. Da eventuell das Spielfeld mittig fest platzieren, damit es immer fester Bestandteil
> des Gesamten ist. Und die uebrigen Sachen koennen gescrollt werden."

**Was gelobt wurde:** Menuefuehrung — schnelles Verstaendnis, gut durchgekommen.

**Was auffiel, in drei Punkten:**

| Nr. | Befund | Stand der Pruefung |
|---|---|---|
| A1 | Landschaft wirkt **verpixelt** | **bestaetigt und behoben:** die Weltkarte zeichnet je Feld in 16, 24, 32, 48, 64 oder 96 px (`WELT_ZOOM_STUFEN`, Standard 48). Die Meshy-Kacheln lagen als 64-px-Datei vor und wurden bei 96 px **hochgerechnet** — das ist Unschaerfe. Sie werden jetzt mit 256 px abgeleitet und immer **herunter**gerechnet |
| A2 | Beim Aendern einer Kachel **scrollt die Landschaft weg** | **bestaetigt:** `_draw_map` loescht die Zeichenflaeche und zeichnet neu, ohne die Ansicht zu halten. Fest: die Ansicht (Anteil links/oben) wird vor dem Neuzeichnen gemerkt und danach zurueckgesetzt |
| A3 | Vorschlag: **Spielfeld mittig fest**, nur der Rest scrollt | **offen — Entscheidung von Daniel.** Das ist ein Umbau der Ansicht (fester Ausschnitt plus eigene Leiste), kein Fehler |

**Nicht in dieser Datei:** Name, Rolle und Herkunft der testenden Person. Auf Nachfrage nennt Daniel sie;
im Projekt steht sie nicht.
