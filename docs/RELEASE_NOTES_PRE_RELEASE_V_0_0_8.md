# Nebelseetal Remake — Fassung `Nebelseetal_Pre_Release_V_0.0.8.exe`

**Achte veroeffentlichte Fassung.** Sie ist der Schnitt „Karte mittig“ (A3, Weg 1): die Karte, auf der
gebaut wird, steht jetzt oben **mittig**, die Info-Spalte liegt als eigener Rollkasten in Kartenbreite
darunter.

Daniel 02.12.2026: „Die karte auf der man baut sollte mittig sitzen“ — gewaehlter Weg 1. Am selben Tag
entschieden (F-52, Register 715): der klebende Kopf bleibt auch gestapelt, dafuer faellt das Feld von
64 auf 54 px.

## Was sich gegenueber 0.0.7 geaendert hat

| Bereich | Aenderung | Sichtbar im Spiel? |
|---|---|---|
| **Karte mittig (A3)** | Karte 558 x 558 px, 296 px Luft links und 297 px rechts (vorher 658 px, rechts 0) | **ja** |
| **Info-Spalte** | eigener Rollkasten 541 x 195 px direkt unter der Karte, so breit wie sie, mit eigenem Rollbalken | **ja** |
| **Klebekopf (F-52)** | Titel und Name bleiben beim Rollen oben stehen — jetzt auf einer eigenen Leinwand, weil Tk die bedienbaren Bloecke (Canvas-Fenster) immer darueber zeichnet | **ja** |
| **Mausrad** | rollt den Kasten, wenn der Zeiger darueber liegt (vorher rollte immer die Seite) | **ja** |
| **Dorfuebersicht** | wird im Kasten mit 428 px gemessen und nicht mehr abgeschnitten (sie meldete vorher 1 px) | **ja** |
| **Schleier** | der Panorama-Ausschnitt des Kastens kommt jetzt aus derselben Stelle wie der Hintergrund dahinter (vorher Versatz 464 statt 176) | ja, leise |
| Feldgroesse | 64 auf **54 px** (F-52: der Kasten braucht Hoehe) | **ja** |

## Pruefstand dieser Fassung

- **Voller Sammellauf: 240 von 240 gruen, 0 rot, 0 ausgesetzt**, 240 Dateien,
  **12.408 bestandene Pruefungen, 0 Fehler**, 1124 s (`docs/audits/sammellauf_20261203_1042.log`).
- Nachgezogene Wachen dieses Schnitts: `test_siedlungsansicht_a9` 54, `test_siedlungsansicht_a10` 47,
  `test_klebekopf_f52` 19, `test_dpi_f51` 53, `test_a3_festes_spielfeld` 13 — alle 0 Fehler.
- Bericht mit allen Messwerten und Bildbelegen: `docs/audits/A3_KARTE_MITTIG_20261203.md`.
- **Ein erster Lauf um 10:15 war rot** (6 Dateien): waehrend er lief, startete ein zweiter Prueflauf
  (10:30, eine Datei) und beide teilten sich die temporaeren Spielordner. Der reine Lauf danach
  (10:42, kein Fremdlauf) war 240 von 240 gruen.

## Bekannte Grenzen (unveraendert)

- Die **Ressourcenleiste** bleibt gezeichnet, bis Daniels Design kommt.
- Das **Dezember-Bildpaket** steht bei 0 von 18 Bildern; sechs neue Haus-Wappen fehlen.
- **Elf Dokumentstellen** tragen `[Textverlust]` (Inhalt war durch ein Steuerzeichen zerstoert,
  nichts erfunden) — Daniels Freigabe steht aus.
- Ein **Bildschirmfoto der Startseite** fehlt weiter; das braucht Daniel.
- Die **Demo startet leer** (kein Spielstand im Paket); `test_demo_leer` haelt das fest.
- **Nur auf Windows getestet** (Windows 11, 64 Bit); kein Ton, keine Musik.

## Dateien

| Datei | Groesse | SHA256 |
|---|---|---|
| `Nebelseetal_Pre_Release_V_0.0.8.exe` | 105.457.805 Byte (100,6 MB) | `3398730fb87c376a0b85d712beea646fea85bb64acb51e3e1bc433381240d51a` |
| `Nebelseetal_Pre_Release_V_0.0.8.zip` | 105.174.356 Byte (100,3 MB) | `8b7bc92a73ca22ea2e1e2ef710dc4fe238aeafe238bd241a239ed3a14528409b` |

Das ZIP enthaelt die EXE und die vier Begleitdateien (`START_HIER.txt`, `BEKANNTE_GRENZEN.txt`,
`FEHLER_MELDEN.txt`, `SYSTEMANFORDERUNGEN.txt`) sowie `SHA256SUMS.txt`; `testzip()` geprueft,
6 Eintraege. Die Startpruefung der EXE zeigt die Passwortsperre mit Eingabefeld und Knopf
„Spiel starten“ (selbst angesehen, danach beide Prozesse beendet, `game.lock` gesichert und entfernt).
