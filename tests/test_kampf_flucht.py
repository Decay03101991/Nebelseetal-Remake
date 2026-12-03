# -*- coding: ascii -*-
"""Regel 2 (Fluchtformel): nach jeder Sequenz wuerfelt die Seite, die unter der Haelfte steht.

Grundlage: `docs/ENTSCHEIDUNGEN_KAMPFREGELN_20261103.md` (Regel 2, von Daniel am 03.11.2026
abgesegnet) und `docs/AUFTRAG_FLUCHTFORMEL_20261203.md` (Bauplan). Handbuch-Zahl: "Jede Einheit hat
40 % Fluchtchance, die pro Kampfsequenz um 5 % steigt" (`docs/original/ORIGINAL_Kampf_und_Punkte.md`,
Zeile 99) -> Grenze 40 + 5 x Sequenz, bei 100 gedeckelt.

Entschieden am 03.12.2026 (Daniel: "deine empfehlung klingt sinnvoll machen wir so"): der Ausgang
bleibt der DREIKLANG (`angreifer`/`verteidiger`/`unentschieden`) - `drachen.py`, `spielschicht`,
`kampfbericht` und `test_kampf` lesen ihn. Die Flucht steht als eigenes Feld
`result["flucht"] = {seite, sequenz, wurf, grenze}`.

Was diese Datei zusichert:
1. RECHNUNG: die Grenze ist 40 + 5 x Sequenz und bei 100 gedeckelt.
2. QUELLE: `kampf.py` fuehrt `flucht_grenze` UND den Wurf; `_sieggeraete` (Regel 8) bleibt unberuehrt.
3. SCHLACHT: in einer Schlacht, in der der Angreifer unter die Haelfte faellt, kommt es (ueber viele
   Keime) zur Flucht - und dann flieht die GANZE ueberlebende Armee, der Ausgang ist `verteidiger`.
4. GEGENPROBE: nicht jeder Keim flieht (der Wurf entscheidet, nicht die Schwelle allein), und eine
   klare Uebermacht kennt keine Flucht.

Aufruf: python -X utf8 tests/test_kampf_flucht.py
"""
from __future__ import annotations

# --- Pruefstand-Kopf (M1, 12.11.2026): Art, Stufe, BETRIFFT, DATEN ----------------
PRUEF_ART = "rechnen"
PRUEF_STUFE = 2
PRUEF_BETRIFFT = ['kampf:*']
PRUEF_DATEN = []
# --- Ende Pruefstand-Kopf -------------------------------------------------------

import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import abschnitt, befund, bericht, check, import_src, messwert

ROOT, SRC = import_src()
import kampf  # noqa: E402


def rechnung():
    """1. Die Grenze der Formel - Zahlen aus dem Handbuch, nicht geschaetzt."""
    abschnitt("1. Grenze des Fluchtwurfs: 40 + 5 x Sequenz, hoechstens 100")
    for seq, soll in ((0, 40), (1, 45), (2, 50), (5, 65), (10, 90), (13, 100), (20, 100)):
        ist = kampf.flucht_grenze(seq)
        check("Sequenz %d ergibt Grenze %d" % (seq, soll), ist == soll, str(ist))
    messwert("grenze_sequenz_1", kampf.flucht_grenze(1), "Prozent")
    messwert("grenze_sequenz_10", kampf.flucht_grenze(10), "Prozent")
    quelle = open(os.path.join(SRC, "kampf.py"), encoding="utf-8").read()
    check("die Grenze steht als eigene Funktion in kampf.py",
          "def flucht_grenze(" in quelle)
    check("der Wurf steht in der Sequenzschleife (Feld flucht im Ergebnis)",
          'result["flucht"] = {"seite"' in quelle)
    check("Regel 8 (_sieggeraete) ist unberuehrt: die alte Formel steht noch dort",
          "min(100, 40 + 5 * sequenzen)" in quelle)
    check("der Dreiklang bleibt: kein vierter Ausgang im Quelltext",
          '"ausgang"] = "flucht"' not in quelle)


def schlacht():
    """2. Im Kampf: unter der Haelfte wuerfelt die Seite; bei Erfolg flieht die GANZE Armee."""
    abschnitt("2. Schlacht: schwacher Angreifer gegen starke Wache")
    angreifer = {"Krieger": 4}
    verteidiger = {"Paladin": 20, "Krieger": 20}
    fluege, ohne_flug = 0, 0
    beispiele = []
    for saat in range(1, 201):
        erg = kampf.fuehre_schlacht(dict(angreifer), dict(verteidiger),
                                    wall_stufe=0, wall_zustand=100.0,
                                    rng=random.Random(saat))
        f = erg.get("flucht")
        if not f:
            ohne_flug += 1
            continue
        fluege += 1
        if len(beispiele) < 3:
            beispiele.append((saat, dict(f), erg["ausgang"]))
        check("Saat %d: die Flucht nennt eine Seite" % saat, f.get("seite") in ("angreifer", "verteidiger"),
              str(f))
        check("Saat %d: Flucht nur, wenn unter der Haelfte gewuerfelt wurde" % saat,
              0 < int(f.get("wurf") or 0) <= int(f.get("grenze") or 0), str(f))
        check("Saat %d: die Grenze ist die der genannten Sequenz" % saat,
              int(f.get("grenze") or 0) == kampf.flucht_grenze(int(f.get("sequenz") or 0)), str(f))
        if f.get("seite") == "angreifer":
            check("Saat %d: der Angreifer flieht, also haelt der Verteidiger das Feld" % saat,
                  erg["ausgang"] == "verteidiger", erg["ausgang"])
            check("Saat %d: geflohene Einheiten stehen in der Liste" % saat,
                  bool(erg.get("geflohen")), str(erg.get("geflohen")))
            check("Saat %d: kein Verteidiger ist geflohen" % saat,
                  all("Verteidiger" not in str(x) for x in erg.get("geflohen") or []),
                  str(erg.get("geflohen"))[:120])
    messwert("keime_mit_flucht", fluege, "von 200")
    messwert("keime_ohne_flucht", ohne_flug, "von 200")
    check("es kommt ueberhaupt zur Flucht (sonst prueft der Test nichts)", fluege >= 1,
          str(fluege))
    check("nicht jeder Keim flieht - der Wurf entscheidet, nicht die Schwelle allein",
          ohne_flug >= 1, str(ohne_flug))
    for saat, f, ausgang in beispiele:
        messwert("beispiel_saat_%d" % saat, f, "Flucht")


def gegenprobe():
    """3. Uebermacht: der Angreifer gewinnt, ohne dass jemand unter die Haelfte faellt."""
    abschnitt("3. Gegenprobe: klare Uebermacht kennt keine Flucht")
    erg = kampf.fuehre_schlacht({"Krieger": 40}, {"Buergerwehr": 1},
                               wall_stufe=0, wall_zustand=100.0, rng=random.Random(7))
    check("der Angreifer siegt", erg["ausgang"] == "angreifer", str(erg["ausgang"]))
    check("keine Flucht im Ergebnis", not erg.get("flucht"), str(erg.get("flucht")))
    # Der eine Verteidiger faellt nicht zwingend (die Konstitutionsprobe laesst ihn ueberleben) -
    # die Gegenprobe ist darum: niemand ist geflohen, der Ausgang kommt aus dem Kampf.
    check("kein Verteidiger ist geflohen (Ausgang aus dem Kampf, nicht aus der Flucht)",
          all("Verteidiger" not in str(x) for x in erg.get("geflohen") or []),
          str(erg.get("geflohen"))[:120])
    messwert("gegenprobe_ausgang", erg["ausgang"], "-")


def drache():
    """4. Ein Drachenkampf hat eigene Schwellen - dort wuerfelt Regel 2 NICHT.

    W-14: der Drache kennt keinen Wall, sondern zwei Schwellen. Wuerde hier zusaetzlich gewuerfelt,
    flieht der Angreifer doppelt so leicht - eine Balance-Aenderung, die niemand entschieden hat.
    """
    abschnitt("4. Drachenkampf: Regel 2 greift nicht")
    treffer = 0
    for saat in range(1, 61):
        erg = kampf.fuehre_schlacht({"Krieger": 4}, {"Paladin": 20}, wall_stufe=0,
                                    wall_zustand=100.0, schwellen=(1, 1),
                                    rng=random.Random(saat))
        if erg.get("flucht"):
            treffer += 1
    check("in 60 Keimen Drachenkampf kommt keine Flucht vor", treffer == 0, str(treffer))
    messwert("drache_fluchten", treffer, "von 60")


if __name__ == "__main__":
    rechnung()
    schlacht()
    gegenprobe()
    drache()
    sys.exit(bericht())
