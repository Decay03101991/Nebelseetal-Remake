# AUFTRAG: Toten Code und sinnlose Wachen im Nebelseetal-Remake finden (02.12.2026)

**Deine Rolle: Prüfer.** Du liest und urteilest. Du änderst **nichts**.

## Verboten (hart)
- Keine Projektdatei ändern, anlegen, verschieben oder löschen — **außer** der einen Ausgabedatei unten.
- Kein `git` (kein commit, kein checkout, kein add), keine Tests starten, keine Fenster öffnen.
- Keine Zahl, keinen Dateinamen, keine Zeilennummer erfinden. Was du nicht gelesen hast, ist `UNBEKANNT`.

## Prüfgegenstand: GENAU dieser Stand
`main` steht auf **`5de5638`**. Deine Arbeitskopie kann inzwischen weiterlaufen — prüfe deshalb
**ausschließlich** diesen Stand:

```
git show 5de5638:src/main.py | ...        (bzw. git show 5de5638:<pfad>)
```

Jede Fundstelle, die du nennst, muss in **diesem** Stand existieren.

## Was hier passiert ist (gemessener Ist-Zustand, nicht nacherzählen)
- Die alte Weltkarten-Ansicht `_render_maps` wurde am 02.12.2026 **gelöscht** (152 Zeilen, samt
  `_welt_zeichnen_aufbau` und `_welt_startansicht`), weil sie seit 01.11.2026 stillgelegt war.
- `MAPS` (5 Regionen: kontinent, wald, berge, sümpfe, portalreich) **bleibt** — der lebende Code
  braucht die Maße (`get_tile`, `self.current_map`).
- **Offen ist der Rest des alten Clusters**, geschätzt rund 290 Zeilen in `src/main.py`:
  `_draw_map`, `_on_map_click`, `_welt_rad`, `_welt_zoom`, `_welt_zoom_prozent`, `_welt_mitte`,
  `_welt_aktueller_ort`, `_welt_zum_aktuellen_ort`, `_toggle_buildings`, `_welt_uebersicht_update`,
  `_welt_uebersicht_zeichnen`, `_welt_uebersicht_kante`, `_welt_legende`, `_welt_detail_zeichnen`,
  `_welt_gebiet_*`, `_welt_ort_name`, `_welt_auswahl_daten`, `_welt_koordinate`,
  `_welt_bewegung_starten`, `_welt_bewegung_abbrechen`, `_welt_bewegen`, `_welt_ort_erkunden`,
  `_enter_map`, `_destroy_map`, `_activate_map`, `_attack_map`, `_welt_gebiet_panel`,
  `_welt_gebiet_wechseln`, `_welt_gebiet_status`, `_welt_gebiet_beschriftung`, `_welt_gebiet_name`.
  Dazu die Attribute `map_canvas`, `welt_gebiet`, `welt_zelle`, `welt_auswahl`, `welt_uebersicht`,
  `welt_detail`, `welt_zoom_label`, `welt_xsb`, `welt_ysb`, `_show_buildings`.

**Wichtig und schon gemessen:** `_activate_map` und `_attack_map` werden von **aktiven** Prüfdateien
benutzt (`tests/test_durchspiel.py:435,440,448`, `tests/test_kampf_einhaengung.py`). `test_weltkarte.py`
ist dagegen **dauerhaft ausgesetzt** (`PRUEF_STUFE`/dokumentiert zurückgezogen) — seine Aufrufe sind
**kein** Beweis für Lebendigkeit.

## Was du liefern sollst
Eine Tabelle, je Symbol eine Zeile. Urteile ausschließlich:
`TOT` (kein Aufrufer außerhalb der toten Gruppe, in `src/`, `tests/`, `tools/` gesucht) ·
`LEBEND` (mindestens ein Aufrufer außerhalb, mit Datei:Zeile) ·
`UNKLAR` (widersprüchlich oder nur dynamisch erreichbar — dann sagen, wodurch).

| Symbol | Datei:Zeile (5de5638) | Aufrufer (Datei:Zeile, alle) | Urteil | Begründung in einem Satz |
|---|---|---|---|---|

Danach drei Abschnitte:

**A. Löschvorschlag in Reihenfolge.** Nur `TOT`-Symbole, in einer Reihenfolge, bei der nach jedem
Schritt alles weiterläuft. Nenne je Schritt die Zeilenzahl, die wegfällt.

**B. Wachen, die mitsterben müssen.** Prüfdateien unter `tests/`, die ausschließlich `TOT`-Code prüfen.
Je Datei: Pfad, wie viele Prüfungen (`check(...)`-Aufrufe), und ob sie aktuell ausgesetzt ist.

**C. Was du NICHT anfassen würdest** — und warum (mindestens drei Punkte; auch Code, der hässlich
aussieht, aber gebraucht wird: nenne den Aufrufer).

## Form
- Höchstens **180 Zeilen**, Markdown, deutsch, keine Emojis.
- Zahlen mit Quelle (`src/main.py:1234`), keine Schätzungen ohne `≈` und Begründung.
- Am Ende genau eine Zeile: `FERTIG <Zeilenzahl>`.

## Ausgabepfad (die EINZIGE Datei, die du schreiben darfst)
`docs/audits/AUDIT_TOTER_CODE_20261202.md`
