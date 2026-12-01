# Eingang: Meshy-Bildassets (30.11./01.12.2026) — gesichtet, gezaehlt, abgelegt

**Stand 01.12.2026, 01:30. Quelle:** Daniel lieferte den Desktop-Ordner `Meshy Bildassets`
(26 ZIPs, 232 MB) plus den alten Auftrag und vier Referenzbilder. Dieses Blatt haelt fest, was
wirklich geliefert wurde — jede Zahl gemessen, nicht aus der Selbstauskunft uebernommen.

**Ablage (nicht im Git, `/archiv/` ist ausgenommen):**

```
archiv/eingaben/20261130_meshy_bildassets/
    zips/            26 ZIPs, Hash je Datei geprueft (Quelle = Kopie)
    masters/         151 PNGs unveraendert, so wie geliefert
    beipack/         Asset-Manifest.txt, AUFTRAG_MESHY_BILDASSETS.txt, 4 alte Referenzbilder
    MANIFEST_SHA256.txt
```

Der Desktop-Ordner ist nach der Hashpruefung geraeumt. `archiv/` steht in `.gitignore`, das Repo
waechst also nicht; die Ablage ist 413 MB.

## 1. Was geliefert wurde (gemessen mit Pillow, `csv`-Inventar im Scratch)

| Gruppe | Dateien | Groesse | Farbtyp |
|---|---|---|---|
| Terrain-Kacheln `tile_*` | 7 | 1024 x 1024 | RGB |
| Stadt-Hintergruende `bg_town_*` (6 Voelker x 5 Gebaeude) | 30 | 1024 x 1024 | RGB |
| Titelbilder `bg_title_*` | 6 | 1536 x 864 | RGB |
| Ladebilder `bg_loading_*` | 6 | 1024 x 1024 | RGB |
| Titelbaender `head_*` | 6 | 1536 x 864 | RGB |
| Leiste + neutrales Band | 2 | 1536 x 864 | RGB / RGBA |
| Dorfmarker `mark_*` | 6 | 1024 x 1024 | 3 davon RGBA |
| Wappen `crest_*` | 6 | 1024 x 1024 | RGB |
| Menue-Icons `icon_menu_*` | 9 | 1024 x 1024 | RGB |
| UI `ui_button`, `ui_panel` | 2 | 1024 x 1024 | RGB |
| Einheiten `icon_unit_*` (Hauptauftrag) | 28 | 1024 x 1024 | 8 davon RGBA |
| Fraktions-Einheiten `icon_unit_<volk>_*` (Nachlauf) | 25 | 1024 x 1024 | RGB |
| Waren `icon_goods_*` | 18 | 1024 x 1024 | 8 davon RGBA |
| **Summe** | **151** | 137 x 1024², 14 x 1536x864 | 19 RGBA, 132 RGB |

**Namensabgleich gegen `Asset-Manifest.txt`:** 151 Namen im Manifest, 151 geliefert,
**0 fehlend, 0 zusaetzlich**. Die Dateinamen sind genau die bestellten (klein, Unterstriche,
keine Umlaute). Bildgleiche Dubletten: **keine** (Pixel-Hash je Datei verglichen).

## 2. Abweichungen vom Auftrag (`AUFTRAG_MESHY_BILDASSETS.txt`)

1. **Transparenz fehlt bei 132 von 151 Dateien** (§3.2 verlangt Alpha fuer jedes Objekt). Gemessen
   am Rand: 19 Dateien haben echte Transparenz; bei den uebrigen ist der Grund eine Flaeche.
   Wichtig fuer die Nutzung: viele haben einen **schwarzen** Grund (verschwindet auf dem dunklen
   Spiel-UI von selbst), die **Wappen und zwei Marker** einen **grauen** (127,127,127 — wuerde als
   graue Platte sichtbar), der Rest einen **gemalten** Grund.
2. **Groessen sind Master, nicht Spielgroessen.** Bestellt waren u. a. 64 x 64 (Kacheln),
   96 x 96 (Waren, Einheiten), 128 x 128 (Wappen), 256 x 256 (Marker), 1142 x 1120 (Stadt).
   Geliefert ist durchgehend 1024 x 1024 (Titel/Baender 1536 x 864) — also **herunterzurechnen**,
   nicht unbrauchbar, aber ein eigener Arbeitsschritt.
3. **Nahtlosigkeit der Kacheln ist nicht belegt.** Der Auftrag verlangt nahtlose Kacheln auf allen
   vier Kanten; eine Einzelkachel beweist das nicht. Pruefung erst beim Einbau (Kante links gegen
   rechts, oben gegen unten messen), nicht vorher behaupten.
4. **Kein Text, kein Wasserzeichen** in den Bildern (Stichproben Kanten/Gruppen angesehen).

## 3. Abrechnung laut Beipack (Selbstauskunft Meshy, NICHT von uns gemessen)

`Asset-Manifest.txt` nennt 9 Credits je Bild: 126 Assets Hauptauftrag (1.134 Credits) plus
25 Fraktions-Einheiten (225 Credits) = **151 Assets, 1.350 Credits**. Das ist die Angabe des
Anbieters; unser Konto zeigt aktuell **1 Credit** Rest — die Bestellung ist also bezahlt und
verbraucht. Pruefbar ist nur der Reststand, nicht die 1.350.

## 4. Was das NICHT ist

Diese Lieferung ist der **alte Auftrag (151 Assets, Voelker-Ebene)** — nicht das Dezember-Bildpaket
mit den 18 Bloecken aus Claudes Zeichner-Fassung. Die Zeile „[Textverlust]“ im Stand-Blatt
bleibt also richtig; hier sind 151 andere Bilder angekommen.

## 5. Offen — Daniels Entscheidungen

1. **Freistellen:** nur die grauen/gemalten Gruende (Wappen, zwei Marker, Menue) oder alle 132?
2. **Spielgroessen ableiten** als zweite Fassung (Originale bleiben) — ja/nein?
3. **Reihenfolge des Einbaus:** Kacheln → Marker/Wappen → Waren → Einheiten → Stadt → Titel/Menue?
4. **25 Fraktions-Einheiten:** ins Spiel oder nur Vorrat?
5. **Nahtlose Kacheln:** reicht Herunterrechnen, oder eigener Neubau der sieben Kacheln?

Bis zu diesen Antworten liegt die Lieferung vollstaendig und hashgeprueft im Archiv; im Spiel ist
noch **kein** Bild eingebaut.

## 6. Was davon seit 01.12.2026 im Spiel ist

| Kategorie | Stand | Beleg |
|---|---|---|
| **Waren-Icons (18)** | **eingeschaltet** - ersetzen die Originalbilder im Lager und in Menüs | `data/meshy_designs.json`; 18 von 18 aufgelöst, 0 tote Pfade |
| **Einheiten-Icons (28 von 28)** | **eingeschaltet** | alle aufgelöst; **Gauner** bekommt das Gauklerbild (`ALIASE` in `src/meshy_designs.py`) - Daniels Entscheidung 01.12.2026: „[Textverlust]“. Die Datei behaelt ihren Namen, damit belegbar bleibt, welches Bild woher kommt |
| **Wappen (6)** | **aus** | gemessen: alle sechs haben einen gemalten grauen Grund (Randanteil 0,16 bis 0,26, Freistellen greift nicht), bei 40 px Anzeigegroesse kein Motiv mehr erkennbar (`docs/wappen_vergleich_20261201.png`) |
| Kacheln, Marker, Stadt, Titel, Lade, Kopfbänder | abgeleitet, aber **aus** | Gründe je Kategorie in `data/meshy_designs.json` unter `warum_noch_aus` |

**Aufbereitung:** `tools/meshy_aufbereiten.py` rechnet die Spielgroessen aus den 1024er-Mastern
(151 Dateien: 56 Flaechen ohne Freistellung, 20 geflutet, 18 schon transparent, 56 mit gemaltem Grund,
1 ohne Groesse - `bar_res_elements`). Jede Ableitung ist nachgemessen: `docs/meshy_aufbereitung.json`.
Der Schalter ist EINE Datei (`data/meshy_designs.json`); aus = altes Bild, fehlende Datei = alter Pfad.

## 7. Geländekacheln: nachgerechnet, noch nicht eingeschaltet

Wie geliefert waren die sieben Kacheln **bis zu 98 Stufen je Kanal zu dunkel** gegenüber der im Auftrag
genannten Zielfarbe und die Kanten passten nicht zusammen (13 bis 25 Stufen Sprung — im 64er-Raster ein
sichtbares Gitter). `tools/meshy_kacheln_naht.py` rechnet beides nach, ohne das Master zu verändern:

| Kachel | Mittelwert vorher | nachher | Soll | Seam-Verhältnis (Naht ÷ normaler Nachbarunterschied) |
|---|---|---|---|---|
| grasland | #47461C | #85A84E | #86A84E | 1,00 |
| steppe | #AF8A4F | #CEB577 | #CDB577 | 0,92 |
| wald | #24361E | #3E6F44 | #3E6E44 | 1,32 |
| huegel | #603C1E | #AF8059 | #B0805A | 1,10 |
| berg | #626A71 | #A7ACBD | #A7ADBD | 1,10 |
| nebelsee | #426379 | #4D89B0 | #4E89B0 | 0,90 |
| sumpf | #3D422E | #5F7A6A | #5E7A6A | 0,88 |

Ein Seam-Verhältnis um 1,0 heißt: der Unterschied zwischen linker und rechter Kante ist so groß wie
der zwischen zwei beliebigen Nachbarspalten — also keine Schnittkante. Zahlen: `docs/meshy_kacheln.json`.

**Entscheidung beim Einbau (01.12.2026):** die Kacheln werden auf die **Spiel-Farben aus
`data/gelaende.json`** gerechnet, nicht auf die Palette aus dem Auftrag. Grund: die Auftragspalette ist
deutlich heller (Grasland #86A84E statt #64794A) und wuerde alle sieben Gelaendefarben der Karte
aendern - damit waere die Kontrastmessung der Dorfmarker (C1) ungueltig. Die hellere Palette bleibt
eine eigene Entscheidung von Daniel; die Zahlen stehen in `docs/meshy_kacheln.json` (dort ist die
Auftragspalette als Soll mitgefuehrt).

**Einschalten ist ein eigener Schritt**, weil die Zielfarben des Auftrags von den heutigen
Geländefarben des Spiels abweichen: die Kontraste der Dorfmarker (C1, gegen alle sieben Geländearten
gemessen) gelten dann nicht mehr und müssen neu gemessen werden.

## 8. Berichtigung 01.12.2026: die Kacheln standen zunaechst NICHT auf der Karte

**Mein Fehler, gemessen:** `weltkarte_malerei.kachel()` benutzte die Texturdatei - aber die **Karte**
(`karte_malen`) malt jedes Feld selbst mit `_MOTIVE` und rief `kachel()` nie auf. Die Aussage "sichtbar:
ja, Weltkarte" war damit **falsch**; die Textur lag nur in Legende und Pruefbogen.

**Jetzt eingebaut (Register 693):** `karte_malen` fuellt jede Flaeche aus der Texturdatei, gedreht und
gespiegelt je Feld (acht Fassungen, damit sich das Muster nicht wiederholt). Weil ein blankes Einsetzen
harte Kachelkanten zeigte, wird nur das **feine Detail** der Textur uebernommen (Hochpass, 40 Prozent)
und die Farbe plus die weichen Uebergaenge weiter aus dem weichgerechneten Farbfeld genommen. Am Bild
angesehen: die Karte wirkt gemalt mit Koernung, die sieben Arten bleiben unterscheidbar.
