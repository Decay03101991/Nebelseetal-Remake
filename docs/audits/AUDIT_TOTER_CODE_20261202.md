# AUDIT: Toter Code und sinnlose Wachen (Stand 5de5638, 02.12.2026)

Pruefgegenstand ist ausschliesslich `git show 5de5638:<pfad>`; Aufrufer gesucht in `src/`, `tests/`, `tools/`. Zeilen sind `src/main.py`, ausser wo eine andere Datei genannt ist.

## Tabelle (je Symbol eine Zeile)

| Symbol | Datei:Zeile | Aufrufer ausserhalb der toten Gruppe | Urteil | Begruendung (ein Satz) |
|---|---|---|---|---|
| _draw_map | main.py:15789 | main.py:19022 (hinter Wache 19019) | UNKLAR | Einziger Aufrufer ausserhalb ist _tick_loop, aber nur hinter der Wache `current_view=="Karten" and hasattr(map_canvas)`, die nie wahr wird (Menuepunkt "Karten" entfallen main.py:10776; map_canvas nirgends gesetzt). |
| _on_map_click | main.py:16130 | keine | TOT | Kein Aufrufer und kein bind; das bind stand im geloeschten _render_maps. |
| _welt_rad | main.py:15476 | keine | TOT | Kein Aufrufer und kein bind. |
| _welt_zoom | main.py:15451 | keine | TOT | Einziger Aufrufer tests/test_weltkarte.py:152,156,159 (dauerhaft ausgesetzt). |
| _welt_zoom_prozent | main.py:15447 | keine | TOT | Einziger Aufrufer _welt_zoom (main.py:15469, tot). |
| _welt_mitte | main.py:15484 | keine | TOT | Einziger Aufrufer _welt_zum_aktuellen_ort (main.py:15510, tot). |
| _welt_aktueller_ort | main.py:15498 | keine | TOT | Einziger Aufrufer _welt_zum_aktuellen_ort (main.py:15503, tot). |
| _welt_zum_aktuellen_ort | main.py:15502 | keine | TOT | Kein Aufrufer. |
| _toggle_buildings | main.py:15785 | keine | TOT | Einziger Aufrufer tests/test_weltkarte.py:319 (ausgesetzt). |
| _welt_uebersicht_update | main.py:15512 | keine | TOT | Nur aus toter Gruppe (main.py:15474,15482,15496,15569) und test_weltkarte.py:173,177,183 (ausgesetzt). |
| _welt_uebersicht_zeichnen | main.py:15542 | keine | TOT | Einziger Aufrufer _draw_map (main.py:15913, tot). |
| _welt_uebersicht_kante | main.py:15533 | keine | TOT | Nur aus _welt_uebersicht_update (15522) und _welt_uebersicht_zeichnen (15554), beide tot. |
| _welt_legende | main.py:15571 | keine | TOT | Kein Aufrufer. |
| _welt_detail_zeichnen | main.py:15706 | keine | TOT | Nur aus toter Gruppe (main.py:15508,16156,16678,16684,16694,16701,16719,16745,16766) und test_weltkarte.py:448 (ausgesetzt). |
| _welt_gebiet_status | main.py:15409 | keine | TOT | Nur aus toter Gruppe (main.py:15425,15594) und test_weltkarte.py:238 (ausgesetzt). |
| _welt_gebiet_name | main.py:15419 | keine | TOT | Nur aus toter Gruppe (main.py:15426,15595). |
| _welt_gebiet_beschriftung | main.py:15423 | keine | TOT | Nur aus _welt_gebiet_wechseln (main.py:15437, tot) und test_weltkarte.py:232,241 (ausgesetzt). |
| _welt_gebiet_wechseln | main.py:15435 | keine | TOT | Einziger Aufrufer tests/test_weltkarte.py:241 (ausgesetzt). |
| _welt_gebiet_panel | main.py:15592 | keine | TOT | Kein Aufrufer; wurde aus dem geloeschten _render_maps gerufen. |
| _welt_ort_name | main.py:15653 | keine | TOT | Einziger Aufrufer _welt_auswahl_daten (main.py:15684, tot). |
| _welt_auswahl_daten | main.py:15666 | keine | TOT | Nur aus _welt_detail_zeichnen (main.py:15722, tot) und test_weltkarte.py:206,271 (ausgesetzt). |
| _welt_koordinate | main.py:15443 | keine | TOT | Nur aus toter Gruppe (main.py:15702,15772,16676,16742,16753). |
| _welt_bewegung_starten | main.py:16671 | keine | TOT | Einziger Aufrufer Knopf in _welt_detail_zeichnen (main.py:15769, tot). |
| _welt_bewegung_abbrechen | main.py:16681 | keine | TOT | Einziger Aufrufer Knopf in _welt_detail_zeichnen (main.py:15775, tot). |
| _welt_bewegen | main.py:16687 | keine | TOT | Einziger Aufrufer _on_map_click (main.py:16151, tot). |
| _welt_ort_erkunden | main.py:16748 | keine | TOT | Einzige Aufrufer Knoepfe in _welt_detail_zeichnen (main.py:15754,15758, tot). |
| _enter_map | main.py:15777 | keine | TOT | Einziger Aufrufer Knopf in _welt_gebiet_panel (main.py:15627, tot). |
| _destroy_map | main.py:15781 | keine | TOT | Einziger Aufrufer Knopf in _welt_gebiet_panel (main.py:15643, tot). |
| _activate_map | main.py:16093 | tests/test_durchspiel.py:435,440 | LEBEND | Von aktiver Pruefdatei gerufen (Kartenwechsel kostet Gold). |
| _attack_map | main.py:16082 | tests/test_durchspiel.py:448; tests/test_kampf_einhaengung.py:340 | LEBEND | Von zwei aktiven Pruefdateien gerufen (Kartenangriff reist als Auftrag). |
| map_canvas | nie gesetzt (nur getattr 15459,15478,15486,15516,15797,16139) | keine | TOT | Attribut wird nirgends zugewiesen; hasattr in der Wache 19019 ist deshalb immer falsch. |
| welt_gebiet | gesetzt main.py:15438 | keine | TOT | Nur in toter Gruppe gesetzt/gelesen (main.py:15555,15669,15795). |
| welt_zelle | gesetzt main.py:15465 | keine | TOT | Nur in toter Gruppe gesetzt/gelesen (main.py:15489,15523,15814). |
| welt_auswahl | gesetzt main.py:15507 | keine | TOT | Nur in toter Gruppe gesetzt/gelesen (main.py:15668,15888,16155,16672,16741,16765). |
| welt_uebersicht | nur getattr main.py:15514,15549 | keine | TOT | Nur in toter Gruppe gelesen. |
| welt_detail | nur getattr main.py:15708 | keine | TOT | Nur in toter Gruppe gelesen. |
| welt_zoom_label | nur getattr main.py:15467 | keine | TOT | Nur in toter Gruppe gelesen. |
| welt_xsb | keine src-Referenz | keine | TOT | Nur tests/test_weltkarte.py:122 (ausgesetzt); in src/ nicht mehr vorhanden. |
| welt_ysb | keine src-Referenz | keine | TOT | Nur tests/test_weltkarte.py:123 (ausgesetzt); in src/ nicht mehr vorhanden. |
| _show_buildings | gesetzt main.py:15786 | keine | TOT | Nur in toter Gruppe gesetzt/gelesen (main.py:15855). |

## A. Loeschvorschlag in Reihenfolge

Nur TOT-Symbole; nach jedem Schritt laeuft alles weiter, weil keine dieser Methoden zur Laufzeit gerufen wird (der Cluster ist seit 01.11.2026 stillgelegt).

1. `_on_map_click` — main.py:16130-16157, 28 Zeilen.
2. Bewegungsblock `_welt_bewegung_starten`, `_welt_bewegung_abbrechen`, `_welt_bewegen`, `_welt_ort_erkunden` — main.py:16671-16767, 97 Zeilen.
3. Grosser `_welt_*`-Block samt `_enter_map`, `_destroy_map`, `_toggle_buildings` — main.py:15409-15787, 379 Zeilen.

Zusammen: 504 Zeilen TOT.

Zwei Funde ausserhalb der Symbol-Liste, die mitsterben muessen:

- Sinnlose Wache in `_tick_loop` main.py:19019-19022 (4 Zeilen): `current_view == "Karten"` ist nie wahr (Menuepunkt entfallen, main.py:10776) und `map_canvas` wird nie gesetzt. Erst nach Entfernen dieser Wache ist `_draw_map` (main.py:15789-15919, 131 Zeilen) sauber TOT und loeschbar.
- `_station_on_map` main.py:16112-16128 (17 Zeilen): nicht in der Liste, aber nur aus `_welt_gebiet_panel` (main.py:15634) und `_welt_detail_zeichnen` (main.py:15763) gerufen; stirbt mit Schritt 3.

## B. Wachen, die mitsterben muessen

| Pruefdatei | check(...) | ausgesetzt? | Anmerkung |
|---|---|---|---|
| tests/test_weltkarte.py | 78 | ja (Kopf "NICHT MEHR IM SAMMELLAUF") | prueft die toten `_welt_*`-Methoden direkt. |
| tests/test_welt_optik.py | 54 | nein | prueft src/welt_optik.py, das nur der tote Cluster importiert. |
| tests/test_welt_optik_fein.py | 99 | nein | prueft src/welt_optik_fein.py, das nur der tote Cluster importiert. |

tests/test_weltkarte.py ist das Zeitzeugnis der alten Weltkarte (Docstring "HISTORISCH"). tests/test_welt_optik.py und tests/test_welt_optik_fein.py testen Module, deren einzige Importe/Verwendungen im toten Cluster liegen (main.py:82,87,15540-15891); mit dem Cluster werden diese Module verwaist.

## C. Was ich NICHT anfassen wuerde — und warum

1. `_activate_map` (main.py:16093) und `_attack_map` (main.py:16082): stehen mitten im toten Cluster, sind aber lebend — Aufrufer tests/test_durchspiel.py:435,440,448 und tests/test_kampf_einhaengung.py:340.
2. Angriffs-Kern main.py:15927-16081 (`_reichsheer_legacy`, `_truppen_nach_rolle`, `_vorraete_des_ziels`, `_angriff_auftrag_starten`): sieht nach altem Karten-Code aus, ist aber der einzige Angriffsweg; Aufrufer u.a. main.py:16090,16425,16608,17045.
3. Bot-/Dorf-/Drachen-Block main.py:16159-16670 (`_bot_doerfer_im_raster`, `_dorf_marke`, `_dorf_kasten`, `_bot_dorf_an`, `_bot_dorf_optionen`, `_truppen_auswahl`, `_drache_an`, `_drachen_optionen`, `_drachen_zeichnen`): wirkt wie Weltkarten-Zeichnung, wird aber von der lebenden Portal-/Siedlungskarte gerufen (main.py:14381,14385,14996,15001-15005,15018-15020).
4. `MAPS`, `self.current_map`, `state.map_tiles`, `state.get_tile`, `state.generate_map`, `state.destroy_map`, `state.active_maps`: leben weiter (main.py:4706,5503,5943,6035,6061,12067; admin_werkzeuge.py:154-177); `_activate_map` und die Adminwerkzeuge brauchen sie.
5. `karten_optik`/`karten_optik_fein` und `weltkarte_malerei`: die lebende Siedlungs-/Portalkarte zeichnet damit (main.py:13071-13224); nicht mit dem toten `welt_optik`/`welt_optik_fein` verwechseln.
6. tests/test_weltkarten_anzeige.py (PRUEF_STUFE=1): ist die aktive Wache, dass `_render_maps`/`_welt_zeichnen_aufbau`/`_welt_startansicht` geloescht bleiben (test_weltkarten_anzeige.py:73-78); sie bleibt, statt mitzusterben.

FERTIG 84
