# Designpaket 30.11./01.12.2026 — was im Spiel ist und was nicht

**Stand 01.12.2026.** Geliefert wurden **151 Bilder** in 26 ZIPs. Diese Tafel sagt für **jedes** Bild,
wo es gelandet ist — oder warum es keinen Platz hat. Kein Bild wird verschwiegen, keines als eingebaut
behauptet, das es nicht ist.

| Gruppe | Anzahl | Stand | Wo es wirkt / warum nicht |
|---|---|---|---|
| **Geländekacheln** | 7 | **im Spiel** | Weltkarte: `weltkarte_malerei.karte_malen` füllt jede Fläche aus der Textur (acht Fassungen je Feld durch Drehen und Spiegeln) und übernimmt nur deren **feines Detail** (Hochpass, 40 %). Auf die Spielfarbe aus `data/gelaende.json` gerechnet (±1 Stufe), nahtlos (Kantenverhältnis 0,92–1,22) |
| **Waren-Icons** | 18 | **im Spiel** | Lager, Handel, Menüs — `WARE_ICONS` über `data/meshy_designs.json`, freigestellte Fassung bevorzugt |
| **Einheiten-Icons** | 28 | **im Spiel** | Ausbildung/Armeeverwaltung — `UNIT_ICONS`; **Gauner** trägt das Gauklerbild (Daniel) |
| **Fraktions-Einheiten** | 25 | **im Spiel** | Ausbildung je Volk: Zwerge, Elfen, Trolle, Ghule, Gnome haben eigene Bilder für Bürgerwehr/Kämpfer/Krieger/Ritter/Paladin. **Menschen haben keine** bekommen — dort gilt das neutrale Bild |
| **Wappen** | 6 | **im Spiel** | Detailpanel bei 64 px, mit Fraktionsnamen. **Nicht** auf der Weltkarte (F-100: Abzeichen dort entfernt); bei 19–40 px wären es nur Farbflecken |
| **Menü-Icons** | 9 | **4 im Spiel, 5 ohne Platz** | Dorfzentrum, Lager, Kaserne und Forschung tragen ihr Bild. Die anderen fünf (Übersicht, Markt, Gilde, Portal, Diplomatie) sitzen auf Menüpunkten **ohne Gebäude** — die Wache `test_gebaeude_icons` hält fest, dass Weltpunkte kein erfundenes Gebäude-Icon bekommen. Kein Bild für Weltpunkte. |
| **Stadt-Kulissen** | 30 | **im Spiel** | Siedlungsansicht: 6 Völker × 5 Kategorien ersetzen das Panorama, 1:1-Ausschnitt wie F-45. Zuordnung Gebäude → Kategorie in `data/stadt_kulissen.json` (**VORSCHLAG**, von Daniel änderbar) |
| **Kopfbänder** | 6 | **im Spiel** | jedes Volk trägt sein eigenes Band in der Portal-Übersicht (780 × 150, aus dem 16:9-Bild geschnitten, Studiogrund entfernt). Daniels Freigabe 01.12.2026: „je nach fraktion die man spielt soll das jeweilige fraktions design verwendet werden“ |
| **Neutrales Band** | 1 | **im Spiel** | der Standard der Zuordnung: greift, wenn kein Volk gewählt ist oder für ein Volk keine Datei da ist |
| **Ressourcenleiste** | 1 | **im Archiv, Reserve** | in drei Stücke geschnitten (16 × 34 / 64 × 34 / 16 × 34), aber nicht eingetragen: die Leiste bleibt gezeichnet, weil Daniel sie **eigenständig designen lassen will**. Liegt in `archiv/eingaben/20261130_meshy_bildassets/ableitungen/leiste_reserve/` |
| **Ladebilder** | 6 | **im Archiv** | der Ladebildschirm zeigt **ein** festes Bild, bevor ein Volk gewählt ist (`assets/loadingpage/`); ein Volks-Ladebild hätte dort keinen Bezug. Im Archiv abgelegt, nicht in `assets` |
| **Titelbilder** | 6 | **im Archiv** | das Spiel hat **keinen** Titelbildschirm; die Startseite im Netz ist `index.html`. Im Archiv abgelegt |
| **Dorfmarker** | 6 | **im Archiv** | die Weltkarte zeigt Dörfer als **Burg** (F-100: kein Abzeichen). Im Archiv abgelegt |
| **UI-Knopf und -Panel** | 2 | **im Archiv** | Knöpfe und Panels werden im Code gezeichnet; einen 9-Slice-Leser für `ui_panel`/`ui_button` gibt es nicht. Im Archiv abgelegt |

**Summe:** 7 + 18 + 28 + 25 + 6 + 9 + 30 + 6 + 1 + 1 + 6 + 6 + 6 + 2 = **151**.

**Bilanz nach Stand (01.12.2026, nach Daniels Freigabe):** **125 im Spiel** (Kacheln 7, Waren 18, Einheiten 28,
Fraktions-Einheiten 25, Wappen 6, Menü 4 von 9, Stadt 30, Kopfbänder 6, neutrales Band 1) · **5 Menü-Icons ohne Platz**
(Menüpunkte ohne Gebäude) · **21 im Archiv** (Ladebilder 6, Titelbilder 6, Marker 6, UI 2, Leistenstücke 1).
Jede Zeile oben nennt den Grund.

**Ablage in `assets/meshy_20261130/` (nur was benutzt wird):** `baender`, `clean`, `einheiten`,
`einheiten_fraktion`, `menue`, `stadt`, `terrain`, `wappen`, `waren`. Alles Ungenutzte liegt im Archiv
(`archiv/eingaben/20261130_meshy_bildassets/ableitungen/`), damit der Bildordner übersichtlich bleibt. Regenerierbar
mit den vier Werkzeugen in `tools/`.

**EINE Schaltstelle:** `data/meshy_designs.json` mit den Kategorien `waren`, `einheiten`, `wappen`,
`menue`, `stadt`, `kacheln`, `marker`, `ladebilder`, `titel`, `kopfbänder`. Aus = altes Bild, fehlende
Datei = alter Pfad. Kein Pfad wird erfunden.

**Wiedergewinnen:** `python tools/meshy_aufbereiten.py` (Spielgrößen, Freistellen),
`python tools/meshy_kacheln_naht.py` (Kachelfarben und Naht), `python tools/meshy_wappen_frei.py`
(Wappen), `python tools/meshy_baender.py` (Kopfbänder und Leistenstücke). Die Master liegen mit Hashes
in `archiv/eingaben/20261130_meshy_bildassets/`.
