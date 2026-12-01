# Nebelseetal Remake — Fassung `Nebelseetal_Pre_Release_V_0.0.5.exe`

**Fuenfte veroeffentlichte Fassung.** Sie ist der Schnitt mit den **neuen Meshy-Designs**: 151 gelieferte
Bilder, davon 18 Waren- und 28 Einheitenbilder im Spiel und sieben Gelaendekacheln, die farbtreu und
nahtlos nachgerechnet wurden.

Daniel 01.12.2026, woertlich: „ich will ausserdem sobald die designs integriert sind wie angekuendigt auf
github die naechste version raus bringen“. Die Bilder sind Daniels Bestellung vom 30.11./01.12.2026
(26 ZIPs, 232 MB); die Ablage mit allen Hashes steht in `docs/EINGANG_MESHY_BILDASSETS_20261130.md`.

## Was sich gegenueber 0.0.4 geaendert hat

| Bereich | Aenderung | Sichtbar im Spiel? |
|---|---|---|
| **Waren-Icons** | 18 neue Bilder ersetzen die alten 18 Warenbilder im Lager, im Handel und in den Menues | **ja** |
| **Einheiten-Icons** | 28 neue Bilder; die Einheit **Gauner** traegt das Gauklerbild (Daniel: „ein gauner stellt aber auch dar was noetig ist zum betruegen“) | **ja** |
| **Gelaendekacheln** | sieben gemalte Kacheln statt gemalter Flaeche; Mittelwert **auf +-1 Stufe** an der Spielfarbe aus `data/gelaende.json`, Kantensprung 0,88 bis 1,32 des normalen Nachbarunterschieds (also keine Schnittkante) | **ja** — Weltkarte |
| **Schalter** | `data/meshy_designs.json` entscheidet je Kategorie; aus = altes Bild, fehlende Datei = alter Pfad | nein |
| **Werkzeuge** | `tools/meshy_aufbereiten.py` (Spielgroessen und Freistellen), `tools/meshy_kacheln_naht.py` (Farbe und Naht), Messberichte in `docs/meshy_aufbereitung.json` und `docs/meshy_kacheln.json` | nein |

## Pruefstand dieser Fassung

- **Voller Sammellauf: 241 von 241 gruen, 0 rot, 2 ausgesetzt** (dieselben zwei dokumentierten:
  `test_oekonomie_kern_unabhaengig`, `test_weltkarte`), **243 Dateien, 12.556 Pruefungen, 0 Fehler,
  100 Befunde** (`docs/audits/sammellauf_20261201_1400.log`, 1002 s).
- Der Lauf startete **nach** dem letzten Fix; die Protokollzeilen 686 und dieser Fassung gehoeren dazu.
- Vier Dateien waren im ersten Lauf rot und sind belegt behoben: Modulkarte (fehlendes Modul),
  Anfuehrungszeichen in zwei Dokumenten, und zweimal die **fehlende Bibliothek `lxml`** im Python nach
  dem Hermes-Update.

## Bekannte Grenzen (ehrlich)

- **Kein fertiges Spiel.** Vorabversion zum Ausprobieren und Fehlersammeln, ohne Kompatibilitaetszusage.
- **Zwei Pruefdateien sind dauerhaft ausgesetzt**, ein Termin zur Wiederaufnahme ist unbekannt.
- **Sechs Wappen bleiben die alten:** die neuen `crest_*`-Bilder haben einen gemalten grauen Grund, der
  sich nicht freistellen laesst, und sind bei 40 px Anzeigegroesse nicht mehr lesbar
  (`docs/wappen_vergleich_20261201.png`). Sie warten auf eine bessere Vorlage.
- **Stadt-Kulissen, Titelbilder, Ladebilder und Kopfbänder sind noch nicht eingebaut** — 30, 6, 6 und
  6 Bilder liegen fertig abgeleitet im Archiv (`archiv/eingaben/20261130_meshy_bildassets/ableitungen/`).
- **Ressourcenleiste:** geliefert wurde eine 1536x864-Datei statt der drei Stuecke 16x34 / 64x34 / 16x34.
  Das Aufteilen ist noch nicht entschieden.
- **Dezember-Bildpaket weiter 0 von 18:** die 151 Bilder dieser Fassung sind der aeltere Auftrag auf
  Voelker-Ebene, nicht das Paket aus Claudes Zeichner-Fassung.
- Der Bildschirmfoto-Platzhalter auf der Startseite ist noch leer: **das Foto kommt von Daniel**.
- Kein Sieg, sondern Ruhm: vier Auszeichnungen. Die Partie endet nicht mit einem Siegbildschirm.
