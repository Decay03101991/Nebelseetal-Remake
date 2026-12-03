# A3 „Karte mittig“ — Bericht des Umbaus (03.12.2026, Register 716)

Auftrag: Daniel, „Die karte auf der man baut sollte mittig sitzen“, gewaehlter Weg 1 (Karte mittig
oben, Info-Spalte darunter in einem eigenen Rollkasten). F-52 fuer die gestapelte Fassung ist am
02.12.2026 entschieden (Register 715): der Klebekopf bleibt, das Feld faellt von 64 auf 54 px.

## 1. Was jetzt im Fenster steht (gemessen, nicht geschaetzt)

Fenster 1560 x 940, Inhaltsflaeche **1151 x 785 px**:

| Groesse | vorher | nachher |
|---|---|---|
| Karte | 658 x 658 px, x = 493 | **558 x 558 px, x = 296, y = 16** |
| Luft links / rechts | 493 / 0 | **296 / 297** |
| Rollkasten | 476 x 785 px links daneben | **541 x 195 px bei x = 296, y = 574** |
| Rollbalken | 17 px, zwischen Spalte und Karte | **17 x 195 px, immer vorhanden, rechts im Kasten** |
| Rollbereich (Inhalt) | 805 px | **786 px** |
| Dorfuebersicht | 407 x 80 px | **428 x 80 px** (Wunsch 428, nicht abgeschnitten) |
| Mausrad | rollte die Seite | **rollt den Kasten, wenn der Zeiger darueber liegt** |

Bildbelege (Ausschnitt am Widget, DPI-Faktor 1,5 gemessen):
`docs/audits/siedlungsansicht_karte_mittig_20261203.png` (ganze Flaeche),
`..._gerollt.png` (Kopf klebt, Dorfuebersicht sichtbar), `..._kasten.png` (der Kasten allein).

## 2. Die Rechnung (eine Stelle: `siedlungs_masse`)

    f            = min(64, (H - KOPF - 18 - LUFT - SPALTE_UNTER_MIN) // 10, (W - rb - 18) // 10)
    Karte        = 10 * f + 18
    Kastenbreite = Karte - rb
    Kastenhoehe  = max(190, H - KOPF - Karte - LUFT)

KOPF = 16, LUFT = 16, SPALTE_UNTER_MIN = 190 (neue Konstanten `SIEDLUNGS_KOPF`,
`SIEDLUNGS_SPALTE_UNTER_MIN`). `uebereinander` ist immer `True`; die Nebeneinander-Fassung (F-47)
ist abgeloest. Neue Schluessel der Rueckgabe: `kopf`, `spalte_hoehe`.

Beispiele: (1151, 785) -> 54 / 558 / 541 / 195. (1037, 589) -> 34 / 358 / 341 / 199.
(1127, 764, rb 21) -> 52 / 538 / 517 / 194. (615, 565) -> 32 / 338 / 321 / 195.

## 3. Fuenf Fehlstellen, die der Umbau sichtbar gemacht hat (alle behoben)

1. **Die Bloecke des Kastens massen 1 x 1 px.** Ein Canvas-Fenster ausserhalb des Sichtbereichs wird
   von Tk nicht zugeordnet; `winfo_height` meldet dann 1. Die Hoehe des Fensterobjekts kommt jetzt
   aus `winfo_reqheight` nach `update_idletasks`. Beleg: die Dorfuebersicht misst im Kasten 428 px,
   vorher 1 px.
2. **F-52 war gestapelt kaputt.** Tk zeichnet Canvas-FENSTER immer ueber allen Canvas-Elementen;
   beim Rollen schob sich die Bauauswahl ueber den klebenden Kopf, `tag_raise` half nicht (im Bild
   belegt). Der Kopf ist jetzt eine **eigene Leinwand** ueber dem Rollkasten
   (`_spalte_kopf_bauen`, `_spalte_kopf_hoehe`); gemessen nach dem Rollen: Kopf bei y = 763
   unveraendert, Inhalt von 76 auf 471 gewandert.
3. **Der Schleier des Kastens kam aus der falschen Stelle des Panoramas.** `_spalte_versatz` las
   `_siedlungs_groesse`, die waehrend des Aufbaus waechst (gemessen 1088 x 192 -> 1088 x 768):
   Versatz 464 statt 176, also ein sichtbarer Sprung zum Hintergrund dahinter. Jetzt rechnet der
   Versatz aus der Inhaltsflaeche (stabil 1088 x 768 -> 27 / 176).
4. **Eine leinwandbreite Spalte (1134 px) haette die Quelle verlassen.** Sie beginnt bei links = 27
   und braucht Quelle bis x = 1161; das Elfen-Panorama ist **1142 px** breit. Darum ist der Kasten
   so breit wie die Karte (541 px) und steht mittig unter ihr.
5. **Das Mausrad erreichte den Kasten nicht.** `_rad_rollen` rollte immer die Seite. Liegt der
   Zeiger ueber dem Kasten, rollt jetzt der Kasten.

## 4. Wachen nachgezogen (nicht abgeschwaecht)

| Datei | vorher | nachher | was sich aendert |
|---|---|---|---|
| `test_siedlungsansicht_a9` | 39/0/0 | **54/0/0** | Sollwerte aus der neuen Formel; Lage: Karte waagerecht mittig, Kasten darunter und mittig; Tabelle wird zum Messen hereingerollt; Mausrad |
| `test_siedlungsansicht_a10` | 48/0/0 | **47/0/0** | Kopf zaehlt als eigene Leinwand (Text dort), der eine Schleierfeld-Pruefpunkt fuer den Kopf entfaellt mit Begruendung |
| `test_klebekopf_f52` | 16/0/0 | **19/0/0** | neue Bauform: eigene Leinwand, Stapelreihenfolge, Kopf steht beim Rollen still |
| `test_dpi_f51` | 53/0/0 | **53/0/0** | Zahlen der gestapelten Formel, Identitaet Leinwand + Rollbalken = Kartenbreite |
| `test_a3_festes_spielfeld` | 13/0/0 | **13/0/0** | unveraendert gruen |

Ausserdem gruen: `test_auswahl_m2` 33, `test_auswahlrahmen_c2` 17, `test_dorfzentrum_ist_lager` 82,
`test_gpt_baumenue_kategorien_fix04` 5 Tests, `test_gpt_originalkarten_baukasse` 4 Tests,
`test_gpt_originalkarten_feldklick` 2 Tests, `test_gpt_wall_gui` 4 Tests,
`test_originalkarten_only` 7 Tests, `test_pruefstand_kopf` 33, `test_spieltest1_befunde` 28,
`test_spieltest2_befunde` 19, `test_startspiel` 62, `test_wall_verteidigung` 13.

## 5. Was offen bleibt

- Der volle Sammellauf ueber alle Dateien steht noch aus (Start nach diesem Bericht).
- Der Kasten ist 195 px hoch; ueber dem 60-px-Klebekopf bleiben **135 px** sichtbarer Inhalt. Mit
  dem Mausrad ist das bedienbar, mit dem Balken muehsam. Wenn Daniel mehr sehen will, ist die
  Stellschraube `SIEDLUNGS_SPALTE_UNTER_MIN` (190) - jedes Feld weniger kostet 10 px Karte.
- Die Spaltenbreite ist auf Kartenbreite entschieden (Grund: Panorama 1142 px). Volle Breite waere
  eine Zeile in `siedlungs_masse` - dann braucht der Schleier eine eigene Quelle.
