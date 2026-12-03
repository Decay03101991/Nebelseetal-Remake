# Nebelseetal Remake — Fassung `Nebelseetal_Pre_Release_V_0.0.9.exe`

**Neunte veroeffentlichte Fassung.** Sie ist der Schnitt mit **Kampfregel 2 (Fluchtformel)** — der
ersten der drei noch offenen Regeln aus der am 03.11.2026 abgesegneten Liste.

## Was sich gegenueber 0.0.8 geaendert hat

| Bereich | Aenderung | Sichtbar im Spiel? |
|---|---|---|
| **Fluchtformel (Regel 2)** | Nach jeder Nahkampf-Sequenz wuerfelt eine Seite, deren einsatzfaehige Nahkaempfer **unter die Haelfte des Schlachtbeginns** gefallen sind. Erfolg bei **≤ 40 + 5 × Sequenznummer** (Handbuch: 40 % Fluchtchance, +5 % je Sequenz, bei 100 gedeckelt). Bei Erfolg flieht die **ganze Armee**; die Einheiten stehen nach der Schlacht wieder zur Verfuegung | **ja** — im Kampfbericht steht „Flucht: angreifer unter 3 von 8 Nahkämpfern, Wurf 27 gegen Grenze 50 — die ganze Armee zieht sich zurück“ |
| **Ausgang unveraendert** | Der Ausgang bleibt der Dreiklang Angreifer / Verteidiger / Unentschieden; die Flucht steht zusaetzlich als Feld `flucht` im Ergebnis (Entscheidung Daniel 03.12.2026). Flieht der Angreifer, haelt der Verteidiger das Feld | ja, im Bericht |
| **Drachenkampf ausgenommen** | Ein Drache hat eigene Schwellen statt Wall; dort entscheidet die Schwelle ueber den Rueckzug. Wuerde zusaetzlich gewuerfelt, waere der Drache still doppelt so schwer | ja, indirekt |

## Pruefstand dieser Fassung

- **Voller Sammellauf: 241 von 241 gruen, 0 rot, 0 ausgesetzt**, 241 Dateien,
  **12.731 bestandene Pruefungen, 0 Fehler**, 1092 s (`docs/audits/sammellauf_20261203_1211.log`).
- **Neue Wache `tests/test_kampf_flucht.py`: 317/0/0** — Grenze der Formel (7 Faelle), Quelltext-Zusagen
  (kein vierter Ausgang, `_sieggeraete` unberuehrt), 200 Keime schwacher Angreifer gegen starke Wache
  (Flucht kommt vor, nicht jeder Keim flieht, Ausgang `verteidiger`, kein Verteidiger geflohen),
  Gegenprobe Uebermacht ohne Flucht, 60 Keime Drachenkampf ohne Flucht.
- Betroffene Wachen alle gruen: `test_kampf` 15, `test_kampfbericht` 108, `test_kampf_einhaengung` 58,
  `test_durchspiel` 64, `test_gesamtsieg` 47, `test_gpt_kampf_forum_neu` 43,
  `test_drachen_einhaengung` 96, `test_anzeigetexte_umlaute` 49.
- **Der erste volle Lauf war rot** (2 Dateien, 13 Fehler): der Fluchtwurf galt zunaechst auch im
  Drachenkampf, und die neuen Berichtszeilen trugen Ersatzschreibweisen. Beides behoben und im Register
  begruendet (Register 720); die Wache wurde um den Drachen-Fall **erweitert**, nicht aufgeweicht.

## Bekannte Grenzen

- Die **Ressourcenleiste** bleibt gezeichnet, bis Daniels Design kommt; **Dezember-Bildpaket 0 von 18**.
- **Elf Dokumentstellen** tragen `[Textverlust]`; ein **Bildschirmfoto der Startseite** fehlt.
- Aus den acht Kampfregeln sind noch **Regel 4** (Beute-Reihenfolge Gold zuerst) und **Regel 6**
  (Mauerreparatur mit Bauzeit) offen.
- Die **Demo startet leer**; **nur auf Windows getestet**; kein Ton.

## Dateien

| Datei | Groesse | SHA256 |
|---|---|---|
| `Nebelseetal_Pre_Release_V_0.0.9.exe` | 105.459.676 Byte (100,6 MB) | `79b4727cee1956de72fb00b595a25fbd944a0e6e59994b5f130a6d3838f6385b` |
| `Nebelseetal_Pre_Release_V_0.0.9.zip` | 105.174.112 Byte (100,3 MB) | `5f2c2542df7c778db4c93e04cda64996427b0792dd4133e84f577b768bf8491d` |

Das ZIP enthaelt die EXE und die vier Begleitdateien sowie `SHA256SUMS.txt`; `testzip()` ok,
6 Eintraege. Startpruefung: Fenster „Nebelseetal Remake“ der 0.0.9-EXE gestartet, Passwortsperre mit
Eingabefeld und Knopf „Spiel starten“ selbst angesehen; danach beide Prozesse beendet, `game.lock`
gesichert und entfernt.
