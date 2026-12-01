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
| **Menü-Icons** | 9 | **im Spiel** | Menüspalte — neun Punkte (Übersicht, Siedlung, Dorfzentrum, Kaserne, Markt, Gilde, Portal, Diplomatie, Forschung) bekommen gemalte Symbole; alle anderen behalten ihr bisheriges |
| **Stadt-Kulissen** | 30 | **im Spiel** | Siedlungsansicht: 6 Völker × 5 Kategorien ersetzen das Panorama, 1:1-Ausschnitt wie F-45. Zuordnung Gebäude → Kategorie in `data/stadt_kulissen.json` (**VORSCHLAG**, von Daniel änderbar) |
| **Kopfbänder** | 6 | **im Spiel** | Portal-Übersicht: fünf Völker tragen ihr eigenes Band (`head_<volk>.png`, aus dem 16:9-Bild geschnitten, Studiogrund entfernt, 780 × 150). **Ghule** behält den bewährten Schnitt aus dem November, weil die Wache `test_portal_kopfleiste` genau diese Datei festhält |
| **Neutrales Band** | 1 | **vorbereitet** | als Standard-Kopfband geeignet, aber der Standard ist der Ghule-Schnitt (siehe oben). Datei liegt bereit |
| **Ressourcenleiste** | 1 | **geschnitten, nicht eingetragen** | aus der einen 1536 × 864-Datei sind drei Stücke geworden (16 × 34 / 64 × 34 / 16 × 34). **Nicht** in `data/ressourcenleiste.json` eingetragen: die Wachen `test_ressourcenleiste` und `test_ressourcenleiste_t08` halten fest, dass die Leiste **gezeichnet** wird (kein Bild, feste Teilezahl). Das ist eine Entscheidung von Daniel |
| **Ladebilder** | 6 | **abgeleitet, kein Platz** | der Ladebildschirm zeigt **ein** festes Bild, bevor ein Volk gewählt ist (`assets/loadingpage/`). Ein Volks-Ladebild hätte dort keinen Bezug. Funktion `hintergrund_optik.pfad_ladebild` liegt bereit |
| **Titelbilder** | 6 | **abgeleitet, kein Platz** | das Spiel hat **keinen** Titelbildschirm; die Startseite im Netz ist `index.html` (wartet auf Daniels Bildschirmfoto). Für einen Titelbildschirm wäre das ein eigener Schnitt |
| **Dorfmarker** | 6 | **abgeleitet, kein Platz** | die Weltkarte zeigt Dörfer als **Burg** (F-100: kein Abzeichen, Daniel 13.11.2026). Die Silhouetten gehören zu einem Marker-Konzept, das es so nicht mehr gibt |
| **UI-Knopf und -Panel** | 2 | **abgeleitet, kein Platz** | Knöpfe und Panels werden im Code gezeichnet (`gebaeude_optik.kasten_bild`); einen 9-Slice-Leser für `ui_panel`/`ui_button` gibt es nicht. Ein eigener Schnitt |

**Summe:** 7 + 18 + 28 + 25 + 6 + 9 + 30 + 6 + 1 + 1 + 6 + 6 + 6 + 2 = **151**.

**EINE Schaltstelle:** `data/meshy_designs.json` mit den Kategorien `waren`, `einheiten`, `wappen`,
`menue`, `stadt`, `kacheln`, `marker`, `ladebilder`, `titel`, `kopfbänder`. Aus = altes Bild, fehlende
Datei = alter Pfad. Kein Pfad wird erfunden.

**Wiedergewinnen:** `python tools/meshy_aufbereiten.py` (Spielgrößen, Freistellen),
`python tools/meshy_kacheln_naht.py` (Kachelfarben und Naht), `python tools/meshy_wappen_frei.py`
(Wappen), `python tools/meshy_baender.py` (Kopfbänder und Leistenstücke). Die Master liegen mit Hashes
in `archiv/eingaben/20261130_meshy_bildassets/`.
