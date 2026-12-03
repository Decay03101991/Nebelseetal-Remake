# Bauauftrag: Regel 2 — Fluchtformel (Stand 03.12.2026, noch NICHT gebaut)

**Warum diese Datei:** Der nächste freie Schnitt nach der abgesegneten Reihenfolge (1 bis 8,
`docs/ENTSCHEIDUNGEN_KAMPFREGELN_20261103.md`) ist **Regel 2**. Sie berührt den Kampfkern, den
Bericht, die Aufrufer und mehrere Wachen — sie braucht darum einen eigenen Schnitt mit vollem
Sammellauf und einem eigenen Release.

## Die Regel (abgesegnet 03.11.2026)

Nach **jeder Nahkampf-Sequenz**: ist die Zahl der **einsatzfähigen Nahkämpfer** einer Seite unter
**50 % des Schlachtbeginns**, würfelt diese Seite **1–100**; Erfolg bei **≤ 40 + 5 × Sequenznummer**.
Bei Erfolg **flieht die GANZE Armee**, die Einheiten stehen danach wieder zur Verfügung.

## Herkunft der Zahlen — getrennt benannt

| Zahl | Herkunft |
|---|---|
| `40 + 5 × Sequenz` | Handbuch, Fluchtchance der Ausrüstung: „Jede Einheit hat 40 % Fluchtchance, die pro Kampfsequenz um 5 % steigt“ (`docs/original/ORIGINAL_Kampf_und_Punkte.md`, Zeile 99) |
| 50-%-Schwelle | **VORSCHLAG** im Entscheidungsdokument, von Daniel am 03.11.2026 mit abgesegnet |
| „ganze Armee“ | Entscheidung Daniel 03.11.2026 (Regel 2 im Wortlaut) |

## Ist-Stand im Code (gemessen 03.12.2026)

- `src/kampf.py` `fuehre_schlacht`: **kein** Fluchtwurf, **kein** Ausgang `flucht`
  (`docs/AUDIT_KAMPFREGELN_20261104.md`, Regel 2: OFFEN).
- Die Formel `40 + 5 * sequenzen` existiert genau einmal, in `_sieggeraete` (Zeile ~130) — sie gehört
  zu **Regel 8** (Ausrüstungsverlust) und bleibt dort unangetastet.
- Die Sequenzschleife läuft `for seq in range(1, 11)`, bricht ab, wenn `not _nah(A) or not _alle(V)`;
  nach jeder Sequenz steht der Block der zweiten Atemphase. **Dort** gehört der Fluchtwurf hin.
- Aufrufer von `fuehre_schlacht`: `src/main.py` (Zeilen 6673, 7298, 7628, 8165, 16534),
  `tools/balancing_messung.py`, `tools/drachen_balancing.py`, dazu die Messschicht.
- Verbraucher von `ausgang`: `src/drachen.py:624` (`gewonnen = ausgang == "angreifer"`),
  `src/spielschicht.py` (setzt selbst), `src/kampfbericht.py` (Beute/Erzählung),
  `tests/test_kampf.py:37` prüft `ausgang in ("angreifer", "verteidiger", "unentschieden")`.

## Die eine offene Entscheidung: vierter Ausgang oder nicht?

**Empfehlung: KEIN vierter Wert für `ausgang`.** Statt dessen:

- `ausgang` bleibt der Dreiklang (`angreifer` / `verteidiger` / `unentschieden`) — dann bleiben
  Punkte, Beute, Drache und alle Wachen unverändert gültig.
  Flieht der **Angreifer**, hält der Verteidiger das Feld → `ausgang = "verteidiger"`.
  Flieht der **Verteidiger**, gewinnt der Angreifer das Feld → `ausgang = "angreifer"`.
- Neu im Ergebnis: `flucht = {"seite": "angreifer"|"verteidiger", "sequenz": n, "wurf": w,
  "grenze": g}`; die geflohenen Einheiten stehen wie bisher in `geflohen` (mit Seitenzusatz).
- Im Bericht eine eigene Zeile: „Flucht: Fluchtchance 45 %, Wurf 23 — die ganze Armee zieht sich zurück.“

**Gegenposition (falls Daniel den vierten Ausgang will):** `ausgang = "flucht"` verlangt Anpassungen in
`drachen.py`, `spielschicht.py`, `kampfbericht.py` und in `test_kampf.py` — mehr Fläche, und jede
Stelle muss dieselbe Frage beantworten („wer hält das Feld?“). Diese Variante braucht Daniels Wort.

## Schnitt in fünf Schritten

1. **Zählung beim Antreten:** `start_aktiv = len([u for u in _nah(A) if _aktiv(u)])` je Seite, direkt
   vor der Sequenzschleife (nach Vorrunde und Fernkampf, damit „Schlachtbeginn“ eindeutig ist).
2. **Wurf nach jeder Sequenz**, nach dem Block der zweiten Atemphase und vor dem Abbruch-Check:
   ```python
   for seite, truppe in (("angreifer", A), ("verteidiger", V)):
       aktiv = [u for u in _nah(truppe) if _aktiv(u)]
       if start_aktiv[seite] and len(aktiv) * 2 < start_aktiv[seite]:
           wurf = rng.randint(1, 100)
           grenze = min(100, 40 + 5 * seq)
           if wurf <= grenze:
               ...  # ganze Armee: rueckzug = True fuer alle ueberlebenden dieser Seite
   ```
   Der Wurf wird **nur einmal je Seite und Sequenz** gemacht; die Grenze ist bei 100 gedeckelt.
3. **Folge:** die fliehende Seite bricht ab (Schleife verlassen), `ausgang` nach der Tabelle oben,
   `result["flucht"]` setzen, eine Zeile ins `logs`.
4. **Wachen nachziehen:** `tests/test_kampf.py` (Dreiklang bleibt — nichts zu ändern, wenn die
   Empfehlung gilt) und eine **neue** Wache `tests/test_kampf_flucht.py` mit festen Keimen:
   (a) unter 50 % und Wurf ≤ Grenze → ganze Armee in `geflohen`, `flucht.seite` gesetzt;
   (b) Wurf über der Grenze → kein Flug, Kampf läuft weiter;
   (c) Grenze deckelt bei 100 (Sequenz 13 rechnerisch, in der Praxis Sequenz 10 → 90);
   (d) Gegenprobe: `_sieggeraete` (Regel 8) bleibt unverändert.
5. **Doku:** Registerzeile, Protokollzeile, `docs/AKTUELLER_STAND.md`; danach voller Sammellauf
   (Start NACH dem letzten Fix), dann Version und Release.

## Was davor geklärt sein muss

- **Die eine Frage oben** (vierter Ausgang ja/nein). Empfehlung: nein.
- Ob die Flucht auch für den **Verteidiger** gilt, wenn er gegen einen Drachen kämpft (dort ist
  `ausgang` nur „angreifer“ oder nicht — `drachen.py:624`). Vorschlag: ja, aber der Drache bleibt
  unberührt; der Wurf gilt der Garnison.
