# Nebelseetal Remake — Fassung `Nebelseetal_Pre_Release_V_0.0.6.exe`

**Sechste veroeffentlichte Fassung.** Sie ist der Schnitt mit dem **eingebauten Designpaket** (Stadt-Kulissen,
Fraktions-Einheiten, Menue-Icons, Kopfbaender je Fraktion, sechs Wappen) und den drei Punkten aus der
anonymen Testerinnen-Rueckmeldung.

Daniel 01.12.2026: „je nach fraktion die man spielt soll das jeweilige fraktions design verwendet werden“
(Kopfbaender) und „die neuen designs gehen vor; das alte war behelfsmaessig“. Die Tafel mit allen 151
gelieferten Bildern und dem Platz oder Grund je Bild steht in `docs/DESIGNPAKET_20261201.md`.

## Was sich gegenueber 0.0.5 geaendert hat

| Bereich | Aenderung | Sichtbar im Spiel? |
|---|---|---|
| **Stadt-Kulissen** | 30 gemalte Kulissen (6 Voelker x 5 Gebaeudekategorien) ersetzen das bisherige Panorama in der Siedlungsansicht; Zuordnung Gebaeude zu Kategorie in `data/stadt_kulissen.json` | **ja** |
| **Fraktions-Einheiten** | 25 Bilder: Zwerge, Elfen, Trolle, Ghule und Gnome zeigen in der Ausbildung ihre eigenen Einheitenbilder. **Die Menschen haben keins bekommen** — dort gilt weiter das neutrale Bild | **ja** |
| **Kopfbaender** | jedes Volk traegt sein eigenes Band (780 x 150) in der Portal-Uebersicht, ohne Voelkerwahl das neutrale Band | **ja** |
| **Menue-Icons** | 4 von 9 im Spiel (Dorfzentrum, Lager, Kaserne, Forschung). Die uebrigen fuenf Menuepunkte (Uebersicht, Markt, Gilde, Portal, Diplomatie) haben **kein Gebaeude** — dort bleibt bewusst kein Bild, die Wache `test_gebaeude_icons` haelt das fest | **ja** |
| **Wappen** | sechs Wappen freigestellt und im Detailpanel bei 64 px, mit Fraktionsnamen. **Nicht** auf der Weltkarte (F-100) — bei 19 bis 40 px waeren es Farbflecken | **ja** |
| **A1 Gelaendekacheln** | von 64 auf **256 px**: die Weltkarte zeichnet je Feld 16 bis 96 px, eine 64-px-Datei wurde bei 96 px hochgerechnet und unscharf | **ja** — Weltkarte |
| **A2 Ansicht halten** | **berichtigt am 02.12.2026 (Register 704):** der Einbau steht in `_draw_map`, und `_draw_map` wurde NUR von der alten Weltkarten-Ansicht aufgerufen - die am 02.12.2026 geloescht wurde. Der Einbau war also **wirkungslos**. Die Beschwerde der Testerin betrifft die Siedlungskarte; dort ist das Feld fest und ohne eigenes Rollen, ein Wegscrollen ist dort nicht moeglich (gemessen, `test_a3_festes_spielfeld`) | nein (berichtigt) |
| **A3 festes Spielfeld** | **berichtigt am 02.12.2026 (Register 703):** die Siedlungskarte ist schon ein festes Spielfeld (658 x 658 px gemessen), die Seite rollt nicht, die Textspalte rollt innen - das ist die Zusage der Rueckmeldung. Der Einbau von Register 692 landete dagegen in der seit 01.11.2026 STILLGELEGTEN Weltkarten-Ansicht und hat keine Wirkung | **ja, aber nicht durch den Einbau von 692** |
| **Schalter** | `data/meshy_designs.json` entscheidet je Kategorie; aus = altes Bild, fehlende Datei = alter Pfad | nein |

## Pruefstand dieser Fassung

- **Voller Sammellauf: 241 von 241 gruen, 0 rot, 2 ausgesetzt**, 243 Dateien,
  **12.569 Pruefungen, 0 Fehler**, 1207 s (`docs/audits/sammellauf_20261201_2039.log`).
- Der erste Lauf dieser Sitzung war **239 von 241**: `test_textqualitaet` war rot, weil der Schreibvorgang
  der Vorsitzung in `docs/DESIGNPAKET_20261201.md` ein schliessendes Anfuehrungszeichen durch das
  Steuerzeichen U+0001 ersetzt hatte (die zitierte Wache-Aussage war damit inhaltlich verloren) und bei
  einem Zitat ein gerades Zeichen stehen liess. Beide Stellen sind berichtigt (Register 698); der zweite
  rote, `test_stufen_f63`, war nur die Folge — er startet `test_textqualitaet` als Unterlauf (Register 699).
- Der Lauf oben startete **nach** dieser Reparatur.

## Bekannte Grenzen (ehrlich)

- **Kein fertiges Spiel.** Vorabversion zum Ausprobieren und Fehlersammeln, ohne Kompatibilitaetszusage.
- **Zwei Pruefdateien sind dauerhaft ausgesetzt** (`test_oekonomie_kern_unabhaengig`, `test_weltkarte`),
  ein Termin zur Wiederaufnahme ist unbekannt.
- **A3 (festes Spielfeld) hat noch kein Mensch gesehen** — gebaut und maschinell geprueft, Sichtpruefung offen.
- **Ressourcenleiste bleibt gezeichnet:** die geschnittenen Stuecke (16 x 34 / 64 x 34 / 16 x 34) liegen als
  Reserve im Archiv, weil Daniel sie eigenstaendig designen lassen will.
- **21 der 151 Bilder haben keinen Platz** und liegen mit Grund im Archiv: Ladebilder 6, Titelbilder 6,
  Dorfmarker 6, UI-Knopf und -Panel 2, Leistenstuecke 1.
- **Dezember-Bildpaket weiter 0 von 18**; die Bilder dieser und der letzten Fassung sind der aeltere Auftrag
  auf Voelker-Ebene, nicht das Paket aus Claudes Zeichner-Fassung 3.
- **Der Bildschirmfoto-Platzhalter auf der Startseite ist noch leer** — das Foto kommt von Daniel.
- **Kein Sieg, sondern Ruhm:** vier Auszeichnungen; die Partie endet nicht mit einem Siegbildschirm.


## Berichtigung (02.12.2026, Register 703)

Diese Fassung hat A3 (festes Spielfeld) als eingebaut gefuehrt. Nachgemessen am 02.12.2026 gilt:

- Der Einbau von Register 692 steht in `_render_maps` - der am 01.11.2026 (S-2, Daniels Wort: „Die Weltkarte soll weg“)
  stillgelegten Weltkarten-Ansicht. Sie ist in keiner Ansichtstabelle verdrahtet und wird nirgends aufgerufen.
- Die Zusage der Rueckmeldung traegt bereits die lebende Siedlungskarte: Seite rollt nicht (Rollbereich 785 = sichtbare
  785 px), Textspalte rollt innen (eigener Rollbalken), Spielfeld steht als eigene Leinwand 658 x 658 px und bleibt beim
  Rollen der Spalte an seiner Stelle (Versatz 0,0). Neue Wache: `tests/test_a3_festes_spielfeld.py` (13 Pruefungen).
- Was weiter offen ist, ist nur „mittig“: das Spielfeld steht rechts neben der Textspalte - so ist es mit F-47
  entschieden.
- **A3 ist berichtigt (Register 703/704):** der Einbau von 692 lag in der stillgelegten Weltkarten-Ansicht,
  die am 02.12.2026 geloescht wurde; die Zusage (festes Spielfeld) traegt die lebende Siedlungskarte schon.
- **A2 ist berichtigt (Register 704):** der Einbau in `_draw_map` war wirkungslos, weil diese Zeichenflaeche nur
  von der geloeschten Ansicht benutzt wurde. Wirksam aus der Rueckmeldung bleibt **A1** (Kacheln 256 px, im Portal).
