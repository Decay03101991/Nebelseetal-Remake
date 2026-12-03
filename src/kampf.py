"""Nebelseetal – Kampfsystem des späteren Original-Forumstexts.

Quelle: docs/quellen/Das_Kampfsystem_Neu_Original.odt (Spielerfund 28.10.2026).
NICHT mit dem früheren Handbuchmodell LE/AT/PA verwechseln!
Frühere Implementierung: kampf_alt_handbuch_2009.py (Rückfallsicherung).

Nur der Kampf wird berechnet; die Spielschicht verbucht Verluste, Beute und Wallzustand.
Einzige Quellen für 15 Kampfprofile: die neue Forumsvorlage unten; für SK,
Belagerungs-Schadensintervalle, Ladung, Wall-Schwellen: einheiten/spieldaten.

Neue Parameter für Bogenbau und Schmiedekunst können je Seite übergeben werden.
Fehlende Bot-Forschung ist bewusst Stufe 0 (nicht ohne Beleg verschenken).
"""
from __future__ import annotations

from collections import Counter
import math
import random
from typing import Any, Dict, Optional

import einheiten as E
import spieldaten

STAND = "2026-10-28.GPT-NE01.wissenswertes"

# (Konstitution %, Kampfwert-Min, Kampfwert-Max, Rüstung, Fernkampfchance %, 
#  Erschöpfung durch Treffer, Schwelle zur Kampfunfähigkeit)
# Basis aus 'Das Kampfsystem.odt'; Kampfwert-Spannen nach dem neueren
# 'WeitereWerteKampfsystem.odt' (Tabelle Einheitenwerte, S. 5/6).
# Konflikt Handbuch 2009 (LE/AT/PA) gegen dieses Forum-Original: Registerpunkt 40 in
# docs/PRUEFREGEL_ORIGINAL.md und docs/PRUEFUNG_ENTWURF_WEGZEIT_KAMPF_20261031.md §3.1.
# (Der frueher hier genannte Ort docs/GPT_NE01_*.md existiert nicht - geprueft 31.10.2026.)
PROFILE = {
    "Bürgerwehr": (5, 1, 12, 0, None, 0, 1),
    "Kämpfer": (15, 4, 22, 2, None, 0, 3),
    "Krieger": (25, 7, 29, 4, None, 0, 5),
    "Ritter": (50, 9, 43, 8, None, 0, 7),
    "Paladin": (70, 17, 57, 12, None, 0, 9),
    "Kurzbogenschütze": (15, 1, 12, 0, 20, 1, 1),
    "Bogenschütze": (25, 1, 12, 0, 30, 2, 2),
    "Langbogenschütze": (35, 1, 12, 0, 55, 3, 3),
    "Armbrustschütze": (45, 3, 14, 2, 70, 4, 4),
    "Streuner": (5, 2, 15, 0, None, 0, 1),
    "Gauner": (15, 2, 20, 0, None, 0, 2),
    "Dieb": (25, 2, 25, 0, None, 0, 3),
    "Meisterdieb": (35, 2, 30, 0, None, 0, 4),
    "Kundschafter": (45, 4, 37, 2, None, 0, 5),
    "Waldläufer": (55, 6, 44, 4, None, 0, 6),
}


def _einheiten(aufstellung: Optional[dict], seite: str) -> list:


    """Baut aus der Aufstellungs-Liste die Kaempfer einer Seite; Karren und Belagerung bleiben draussen."""
    result = []
    for name, anzahl in (aufstellung or {}).items():
        if name not in PROFILE:
            continue  # Karren/Belagerung sind keine Kämpfer
        try:
            n = int(anzahl)
        except (ValueError, TypeError, OverflowError):
            continue
        if n <= 0:
            continue
        kon, lo, hi, ruestung, fern, schaden, schwelle = PROFILE[name]
        for _ in range(n):
            result.append({"name": name, "seite": seite, "kon": kon, "lo": lo,
                           "hi": hi, "ruestung": ruestung, "fern": fern,
                           "fern_schaden": schaden, "schwelle": schwelle,
                           "erschoepfung": 0, "tot": False, "inaktiv": False,
                           "rueckzug": False})
    return result


def _aktiv(u):


    """Kampffaehig? False, wenn tot, inaktiv (Erschoepfung) oder im Rueckzug."""
    return not u["tot"] and not u["inaktiv"] and not u["rueckzug"]


def _nah(truppe):


    """Alle aktiven Nahkaempfer einer Truppe."""
    return [u for u in truppe if _aktiv(u) and u["fern"] is None]


def _fern(truppe):


    """Alle aktiven Fernkaempfer (mit Fernkampfwaffe) einer Truppe."""
    return [u for u in truppe if _aktiv(u) and u["fern"] is not None]


def _alle(truppe):


    """Alle aktiven Einheiten einer Truppe, egal ob nah oder fern."""
    return [u for u in truppe if _aktiv(u)]


def _forschungsstufe(forschung: Optional[dict], name: str) -> int:


    """Forschungsstufe eines Gebiets - gleich ob als Zahl, Verzeichnis oder Objekt abgelegt."""
    w = (forschung or {}).get(name, 0)
    if isinstance(w, dict):
        w = w.get("level", 0)
    elif hasattr(w, "level"):
        w = w.level
    try:
        return max(0, min(10, int(w)))
    except (TypeError, ValueError, OverflowError):
        return 0


def _ausgeschieden(u, rng, protokoll):
    """Konstitutionsprobe (1..100 <= Konstitution => überlebt, aber inaktiv)."""
    if not _aktiv(u) or u["erschoepfung"] < u["schwelle"]:
        return
    u["inaktiv"] = True
    u["tot"] = rng.randint(1, 100) > u["kon"]
    protokoll.append(f"{u['name']}: kampfunfähig durch Erschöpfung "
                     f"({u['erschoepfung']}/{u['schwelle']}), "
                     f"{'gefallen' if u['tot'] else 'überlebt'}")


def _sieggeraete(geraete, sequenzen, rng):
    """Älteres Handbuch: entkommt mit 40% + 5% je Sequenz, unverändert."""
    entkommen, verloren = [], []
    for name, anzahl in (geraete or {}).items():
        if name not in E.alle() or E.rolle(name) not in ("belagerung", "karren"):
            continue
        for _ in range(max(0, int(anzahl))):
            (entkommen if rng.randint(1, 100) <= min(100, 40 + 5 * sequenzen)
             else verloren).append(name)
    return entkommen, verloren


def flucht_grenze(sequenz: int) -> int:
    """Erfolgsgrenze des Fluchtwurfs nach Regel 2 (Register 719).

    Handbuch (S. 22): "Jede Einheit hat 40 % Fluchtchance, die pro Kampfsequenz um 5 %
    steigt" - daraus 40 + 5 x Sequenznummer, nach oben bei 100 gedeckelt. Die Schwelle, AB
    der gewuerfelt wird (50 Prozent einsatzfaehige Nahkaempfer), steht in `fuehre_schlacht`;
    sie ist der VORSCHLAG aus `docs/ENTSCHEIDUNGEN_KAMPFREGELN_20261103.md`.
    """
    return min(100, 40 + 5 * max(0, int(sequenz)))                   # Grenze in Prozent


def _beute(karren, vorraete, faktor: float = 1.0):
    """Wie viel Beute die mitgefuehrten Karren aus dem Vorrat tragen koennen (Ladeplaetze mal Anzahl).

    V-5 (03.11.2026): `faktor` (Haug: Beute +5 %) erhoeht die NUTZBARE LADUNG - damit bleibt die
    Deckelung durch die Karren bestehen und wird nicht umgangen. Ohne Angabe bleibt es bei 1,0.
    """
    try:
        ladefaktor = max(0.0, float(faktor))
    except (TypeError, ValueError):
        ladefaktor = 1.0
    if ladefaktor <= 0.0:
        ladefaktor = 1.0
    kap = sum(E.ladung(name) * max(0, int(n)) for name, n in (karren or {}).items()
              if E.rolle(name) == "karren")
    if ladefaktor != 1.0:
        kap = int(round(kap * ladefaktor))                 # mehr Platz, gleiche Karren
    lager = {n: max(0.0, float(v)) for n, v in (vorraete or {}).items() if v is not None}
    gesamt = sum(lager.values())
    if kap <= 0 or gesamt <= 0:
        return {}
    entnommen = {}
    rest = kap
    for name in sorted(lager):
        x = min(int(lager[name]), int(kap * lager[name] / gesamt), rest)
        if x > 0:
            entnommen[name] = x
            rest -= x
    return entnommen


def fuehre_schlacht(angreifer: Dict[str, int], verteidiger: Dict[str, int],
                    wall_stufe: int = 0, wall_zustand: float = 100.0,
                    angreifer_karren: Optional[Dict[str, int]] = None,
                    verteidiger_karren: Optional[Dict[str, int]] = None,
                    vorraete: Optional[Dict[str, float]] = None,
                    rng: Optional[random.Random] = None,
                    forschung_angreifer: Optional[dict] = None,
                    forschung_verteidiger: Optional[dict] = None,
                    boni_angreifer: Optional[dict] = None,
                    boni_verteidiger: Optional[dict] = None,
                    schwellen: Optional[tuple] = None,
                    zweite_phase: Optional[dict] = None) -> Dict[str, Any]:
    """Führt reproduzierbar eine Schlacht nach der späteren Originalbeschreibung aus.

    Nicht im Dokument geregelte Gerätelager- und Beutemechanik bleibt aus dem
    älteren Handbuch erhalten; siehe GPT-KA01 Quell-/Abweichungsregister.

    V-5 (03.11.2026): `boni_angreifer`/`boni_verteidiger` sind Prozentwerte je Seite, wie sie
    `bottaktik.modifikatoren` bzw. `boni.kampf_werte` liefern: ``{"at": 5.0, "pa": -5.0}`` bzw. mit
    "beute". AT skaliert den NAHKAMPF-Wurf, PA die Ruestung, "beute" die nutzbare Karrenladung.
    Ohne Angabe rechnet die Schlacht exakt wie bisher (Faktor 1,0) - der Zufall bleibt unberuehrt,
    weil weiter dieselben `randint`-Grenzen gezogen werden.

    `zweite_phase` ist Daniels Entscheidung zur Frage 2 (05.11.2026): faellt die Wache des
    Verteidigers UNTER DIE HAELFTE, schlaegt der Feueratem ein ZWEITES Mal zu - mit dem Anteil
    aus dem Dict (`atem_prozent`, bezogen auf die angetretenen Nahkaempfer des Angreifers) und
    nur EINMAL je Gefecht (`unter_anteil`, Vorgabe 0,5). Ohne Angabe oder mit `aktiv=False`
    rechnet die Schlacht wortgleich wie vorher.
    """
    if rng is None:
        rng = random.Random()

    def _prozent(quelle, schluessel: str) -> float:
        """Ein Prozentwert aus einem Boni-Dict - 0,0 bei fehlendem oder kaputtem Wert."""
        if not isinstance(quelle, dict):
            return 0.0
        try:
            return float(quelle.get(schluessel) or 0.0)
        except (TypeError, ValueError):
            return 0.0

    at_a, pa_a = 1.0 + _prozent(boni_angreifer, "at") / 100.0, 1.0 + _prozent(boni_angreifer, "pa") / 100.0
    at_v, pa_v = 1.0 + _prozent(boni_verteidiger, "at") / 100.0, 1.0 + _prozent(boni_verteidiger, "pa") / 100.0
    beute_faktor = 1.0 + _prozent(boni_angreifer, "beute") / 100.0
    stufe = max(0, min(10, int(wall_stufe)))
    zustand = max(0.0, min(100.0, float(wall_zustand)))
    A, V = _einheiten(angreifer, "Angreifer"), _einheiten(verteidiger, "Verteidiger")
    a_wissen = forschung_angreifer or {}
    v_wissen = forschung_verteidiger or {}
    geraet = dict(angreifer_karren or {})
    for n, k in (angreifer or {}).items():
        if E.rolle(n) == "belagerung":
            # Beide Aufrufkonventionen sind erlaubt: Gerät kann im Angreifer-
            # Dict ODER separat übergeben werden. Kein doppeltes Belagerungsgerät.
            geraet.setdefault(n, max(0, int(k)))
    belagerung = {n: k for n, k in geraet.items() if E.rolle(n) == "belagerung"}
    logs = [f"Kampfmodell {STAND}; Wall Stufe {stufe} Zustand {zustand:.1f}%"]
    unsicher = ["Forschungsstand nicht übergeben: Wert 0 statt fiktiver Bot-Forschung"] if (
        forschung_angreifer is None or forschung_verteidiger is None) else []
    result = {"stand": STAND, "ausgang": "unentschieden",
              "kampf_stattgefunden": False, "vorrunde_bestanden": False,
              "sequenzen": [],
              "verluste_angreifer": {}, "verluste_verteidiger": {},
              "geflohen": [], "mauer_zustand": zustand, "beute": {},
              "bericht": "", "unsicher": unsicher}
    def fertig(ausgang):
        result["ausgang"] = ausgang
        result["verluste_angreifer"] = dict(Counter(u["name"] for u in A if u["tot"]))
        result["verluste_verteidiger"] = dict(Counter(u["name"] for u in V if u["tot"]))
        result["geflohen"] = [f"{u['name']} (Angreifer)" for u in A if u["rueckzug"]]
        result["bericht"] = "\n".join(logs)
        return result

    # Ohne Nahkampfeinheiten darf es weder automatischen Sieg noch Beute geben.
    # Ein reiner Fernkampftrupp darf schiessen, erobert aber nichts im Nahkampf.
    if not A:
        logs.append("Keine eigenen Kampfeinheiten: kein Kampf, keine Beute")
        return fertig("unentschieden")

    # Wallvoraussetzung vor der Schlacht; SK und Intervalle bleiben Originaldaten.
    if stufe:
        wall = spieldaten.wallstufen()[stufe - 1]
        # Neu gefundenes Originalforum: die Fußtruppen-Schwelle wird von
        # NAHKAMPFeinheiten überwunden. Fernkämpfer zählen nicht dazu;
        # sonst könnten reine Bogenschützen ohne Sturmtruppen Wall 1 öffnen.
        foot_sk = sum(E.schlagkraft(u["name"]) for u in _nah(A))
        siege_sk = sum(E.schlagkraft(n) * int(k) for n, k in belagerung.items())
        faktor = zustand / 100.0
        if foot_sk < float(wall["schwellenwert_fussttruppen"]) * faktor:
            logs.append("Fußtruppen: Schwelle nicht erreicht; die Truppen ziehen sich zurück; kein Kampf")
            return fertig("unentschieden")
        schwelle_bel = wall.get("schwellenwert_belagerungswaffen")
        if schwelle_bel is not None and siege_sk < float(schwelle_bel) * faktor:
            logs.append("Belagerungs-Schlagkraft zu gering: Schwelle nicht erreicht; die Truppen ziehen sich zurück; kein Kampf")
            return fertig("unentschieden")
    # W-14 Teil 2 (05.11.2026): der Drache hat KEINEN Wall. Statt der Wallstufe gelten seine
    # beiden eigenen Schwellen (Schuppen). Die Rechnung ist wortgleich die der Wallvorrunde -
    # dieselbe Schlagkraft, dieselbe Reihenfolge, dieselbe Folge (Rückzug, kein Kampf).
    elif schwellen:
        foot_sk = sum(E.schlagkraft(u["name"]) for u in _nah(A))
        siege_sk = sum(E.schlagkraft(n) * int(k) for n, k in belagerung.items())
        try:
            grenze_fuss, grenze_bel = int(schwellen[0]), int(schwellen[1])
        except (TypeError, ValueError, IndexError):
            grenze_fuss, grenze_bel = 0, 0
        logs.append("Drachenschuppen: Fußtruppen %d gegen %d, Belagerung %d gegen %d"
                    % (foot_sk, grenze_fuss, siege_sk, grenze_bel))
        if foot_sk < grenze_fuss:
            logs.append("Fußtruppen: Schwelle nicht erreicht; die Truppen ziehen sich zurück; kein Kampf")
            return fertig("unentschieden")
        if siege_sk < grenze_bel:
            logs.append("Belagerungs-Schlagkraft zu gering: Schwelle nicht erreicht; die Truppen ziehen sich zurück; kein Kampf")
            return fertig("unentschieden")

    result["vorrunde_bestanden"] = True
    result["kampf_stattgefunden"] = True
    # Regel 2 (Register 719): Maszstab der 50-Prozent-Schwelle sind die einsatzfaehigen
    # Nahkaempfer BEIM ANTRETEN - gezaehlt nach der Vorrunde, aber vor dem ersten Fernkampf,
    # damit "Schlachtbeginn" nicht von der Reihenfolge der Wuerfe abhaengt.
    flucht_start = {"angreifer": len(_nah(A)), "verteidiger": len(_nah(V))}

    # Schutz in Türmen: jeweils beste 10/30 Nahkämpfer des Angreifers.
    schutz = 10 * int(belagerung.get("Belagerungsturm", 0)) + \
             30 * int(belagerung.get("Großer Belagerungsturm", 0))
    geschuetzt = {id(u) for u in sorted(_nah(A),
                 key=lambda u: (u["hi"], u["kon"]), reverse=True)[:max(0, schutz)]}

    # Mauerstufe + 1 echte Vorrunden – selbst ohne Mauer genau eine.
    # Beide Seiten treffen Entscheidungen vor Verrechnung der Rundenerschöpfung.
    for runde in range(stufe + 1):
        schuesse = []
        for schuetze_seite, gegner, wissen, abzug in (
            (A, V, a_wissen, 0.05 * stufe * (zustand / 100.0)),
            (V, A, v_wissen, 0.0),
        ):
            for schuetze in _fern(schuetze_seite):
                ziele = _nah(gegner) or _fern(gegner)
                if not ziele:
                    continue
                ziel = rng.choice(ziele)
                chance = schuetze["fern"] / 100.0 + \
                         0.02 * _forschungsstufe(wissen, "Bogenbau") - abzug
                if schuetze_seite is V and id(ziel) in geschuetzt:
                    chance -= 0.30
                chance = max(0.0, min(1.0, chance))
                if rng.random() < chance:
                    schuesse.append((ziel, schuetze["fern_schaden"]))
        for ziel, schaden in schuesse:
            ziel["erschoepfung"] += schaden
        zeilen = [f"Fernkampf-Vorrunde {runde + 1}/{stufe + 1}: {len(schuesse)} Treffer"]
        for u in A + V:
            _ausgeschieden(u, rng, zeilen)
        logs.extend(zeilen)
        result["sequenzen"].append("\n".join(zeilen))

    # Mauerschaden erst NACH sämtlichen Schussvorrunden: beeinflusst nächsten Kampf.
    mauerschaden = 0
    for name, menge in (belagerung.items() if stufe else ()):
        minimum, maximum = E.mauer_schaden(name)
        for _ in range(max(0, int(menge))):
            if maximum > 0:
                mauerschaden += max(0, rng.randint(minimum, maximum) - stufe)
    result["mauer_zustand"] = max(0.0, zustand - mauerschaden)
    logs.append(f"Mauerschaden nach Fernkampf: {mauerschaden}; Zustand {result['mauer_zustand']:.1f}%")

    ursprung_fern = len(_fern(A))
    rueckzug_je_runde = math.ceil(ursprung_fern * 0.2)
    # Zweite Atemphase (Frage 2, 05.11.2026): VOR dem Nahkampf vorbereiten. Gezaehlt wird die
    # Wache, die jetzt noch steht - faellt sie unter den Anteil, brennt der Atem ein zweites Mal.
    zp_aktiv = bool(isinstance(zweite_phase, dict) and zweite_phase.get("aktiv", True))
    try:
        zp_prozent = float((zweite_phase or {}).get("atem_prozent") or 0.0)
        zp_anteil = float((zweite_phase or {}).get("unter_anteil") or 0.5)
    except (TypeError, ValueError):
        zp_prozent, zp_anteil = 0.0, 0.5
    zp_aktiv = zp_aktiv and zp_prozent > 0
    zp_wache_start = len(_alle(V))                                        # Wache beim Antreten
    zp_fusstruppen = len([u for u in A if u["fern"] is None])             # Nahkaempfer beim Antreten
    zp_gefeuert = False                                                   # nur EINMAL je Gefecht
    if zp_aktiv:                                                          # nur bei eingeschalteter Phase
        result["zweite_phase"] = {"atem_prozent": zp_prozent, "unter_anteil": zp_anteil,
                                  "ausgeloest": False, "verluste": 0}
    nahkampf_sequenzen = 0
    for seq in range(1, 11):
        if not _nah(A) or not _alle(V):
            break
        nahkampf_sequenzen = seq
        protokoll = [f"Nahkampf-Sequenz {seq}"]
        # 20 % der ursprünglich vorhandenen angreifenden Schützen ziehen
        # sich je Sequenz zurück, die stärksten zuerst.
        for u in sorted(_fern(A), key=lambda x: (x["fern"], x["kon"]), reverse=True)[:rueckzug_je_runde]:
            u["rueckzug"] = True
            protokoll.append(f"{u['name']} zieht sich zurück")
        for kaempfer in sorted(_nah(A), key=lambda u: (u["hi"], u["kon"])):
            if not _aktiv(kaempfer):
                continue
            ziele = _nah(V) or _fern(V)
            if not ziele:
                break
            ziel = rng.choice(ziele)
            a_wurf = rng.randint(kaempfer["lo"], kaempfer["hi"])
            v_wurf = rng.randint(ziel["lo"], ziel["hi"])
            a_kampf = (a_wurf * at_a * (1 + 0.10 * _forschungsstufe(a_wissen, "Schmiedekunst"))
                       - ziel["ruestung"] * pa_v * (1 + 0.10 * _forschungsstufe(v_wissen, "Schmiedekunst"))
                       - kaempfer["erschoepfung"])
            v_kampf = (v_wurf * at_v * (1 + 0.10 * _forschungsstufe(v_wissen, "Schmiedekunst"))
                       - kaempfer["ruestung"] * pa_a * (1 + 0.10 * _forschungsstufe(a_wissen, "Schmiedekunst"))
                       - ziel["erschoepfung"])
            protokoll.append(f"{kaempfer['name']} {a_kampf:.2f} gegen {ziel['name']} {v_kampf:.2f}")
            loser = [ziel] if a_kampf > v_kampf else ([kaempfer] if a_kampf < v_kampf
                                                       else [kaempfer, ziel])
            for u in loser:
                u["erschoepfung"] = max(u["erschoepfung"], u["schwelle"])
                _ausgeschieden(u, rng, protokoll)
            if len(loser) == 1:
                sieger = kaempfer if loser[0] is ziel else ziel
                if _aktiv(sieger):
                    sieger["erschoepfung"] += 2
                    _ausgeschieden(sieger, rng, protokoll)
        result["sequenzen"].append("\n".join(protokoll))
        logs.extend(protokoll)
        # Zweite Atemphase: die Wache ist unter ihren Anteil gefallen (Frage 2, 05.11.2026).
        if zp_aktiv and not zp_gefeuert and zp_wache_start > 0 \
                and len(_alle(V)) * 2 < zp_wache_start:                   # UNTER der Haelfte
            zp_gefeuert = True                                            # nur einmal je Gefecht
            zp_verluste = max(0, int(round(zp_fusstruppen * zp_prozent / 100.0)))
            getroffen = []                                                # wen der Atem trifft
            for u in sorted(_nah(A), key=lambda x: (x["hi"], x["kon"])):   # die schwaechsten zuerst
                if len(getroffen) >= zp_verluste:
                    break
                u["inaktiv"] = True                                       # kampfunfaehig
                u["tot"] = True                                           # gefallen
                getroffen.append(u["name"])
            zeile = ("Zweiter Feueratem: die Wache steht unter %d von %d - %d Nahkämpfer fallen"
                     % (int(zp_wache_start * zp_anteil), zp_wache_start, len(getroffen)))
            logs.append(zeile)                                            # im Bericht sichtbar
            result["sequenzen"].append(zeile)                             # eigene Sequenz
            result["zweite_phase"].update({"ausgeloest": True, "verluste": len(getroffen)})
        # Regel 2 (Fluchtformel, abgesegnet 03.11.2026, gebaut Register 719): nach JEDER Sequenz
        # wuerfelt eine Seite, deren einsatzfaehige Nahkaempfer UNTER DER HAELFTE des
        # Schlachtbeginns stehen. Erfolg bei <= flucht_grenze(seq); dann flieht die GANZE Armee
        # und die Einheiten stehen danach wieder zur Verfuegung (`rueckzug` = geflohen).
        # Ein DRACHENKAMPF (W-14) hat eigene Schwellen statt Wall und Vorrunde; dort entscheidet die
        # Schwelle ueber den Rueckzug. Regel 2 gilt der urspruenglichen Schlacht - der Wurf hier
        # wuerde den Drachen still doppelt so schwer machen, ohne dass das jemand entschieden hat.
        if not schwellen:
            for seite, truppe in (("angreifer", A), ("verteidiger", V)):
                if result.get("flucht"):                                # es flieht nur EINE Seite
                    break                                               # Wurf fuer die andere entfaellt
                start = flucht_start.get(seite, 0)                      # Nahkaempfer beim Antreten
                aktiv = len(_nah(truppe))                               # einsatzfaehig jetzt
                if not start or not aktiv:                              # keine Nahkaempfer (mehr)
                    continue                                            # dann kein Wurf - Tote fliehen nicht
                if aktiv * 2 >= start:                                  # nicht unter der Haelfte
                    continue                                            # kein Wurf
                wurf = rng.randint(1, 100)                              # EIN Wurf je Seite und Sequenz
                grenze = flucht_grenze(seq)                             # 40 + 5 x Sequenz, max 100
                if wurf > grenze:                                       # Wurf misslungen
                    zeile = ("Flucht %s: %d von %d Nahk\u00e4mpfern, Wurf %d gegen Grenze %d - "
                             "die Armee h\u00e4lt" % (seite, aktiv, start, wurf, grenze))
                    logs.append(zeile)                                  # im Bericht sichtbar
                    result["sequenzen"].append(zeile)                   # eigene Zeile
                    continue
                for u in truppe:                                        # die GANZE Armee
                    if not u["tot"]:                                    # Tote fliehen nicht
                        u["rueckzug"] = True                            # geflohen, spaeter verfuegbar
                result["flucht"] = {"seite": seite, "sequenz": seq,
                                    "wurf": wurf, "grenze": grenze}     # fuer Bericht und Wachen
                zeile = ("Flucht: %s unter %d von %d Nahk\u00e4mpfern, Wurf %d gegen Grenze %d - "
                         "die ganze Armee zieht sich zur\u00fcck" % (seite, aktiv, start, wurf, grenze))
                logs.append(zeile)                                      # im Bericht sichtbar
                result["sequenzen"].append(zeile)                       # eigene Zeile
            if result.get("flucht"):                                    # eine Seite ist geflohen
                break                                                   # Sequenzschleife endet
        if not _alle(V) or not _nah(A):
            break

    if not _alle(V) and not _nah(A):
        # Kein Sieger, wenn beide Nahkampfseiten gleichzeitig ausscheiden.
        ausgang = "unentschieden"
    elif not _alle(V) and _alle(A):
        ausgang = "angreifer"
    elif not _nah(A):
        ausgang = "verteidiger"
    else:
        ausgang = "unentschieden"
    # Nicht zurückgezogene Schützen werden bei Niederlage überrannt und
    # müssen wie im Forumstext die Konstitutionsprobe bestehen.
    if ausgang == "verteidiger":
        for u in _fern(A):
            u["inaktiv"] = True
            u["tot"] = rng.randint(1, 100) > u["kon"]
            logs.append(f"{u['name']} überrannt: {'gefallen' if u['tot'] else 'entkommen'}")

    if ausgang == "angreifer":
        # K1 (Gesamtaudit 11.11.2026, Register 399): hier stand `result["beute"] = _beute(...)`.
        # Das war eine ZWEITE Beutezahl neben der gebuchten: `_beute` kennt nur die Ladungsgrenze,
        # die Buchung (`kampfbericht.beute_am_ziel`) staffelt zusaetzlich nach Wallzustand,
        # ueberlebenden Verteidigern und Vorrat. Gemessen (Handkarren, 100/100): hier 40/40,
        # gebucht 10/10 - der Bericht nannte Gut, das nie im Lager lag.
        # Neu: der Kampf rechnet mit DERSELBEN Formel (`kampfbericht.beute_staffel`) und denselben
        # Eingaben, die der Aufrufer zum Buchen nimmt (Karren, Vorrat, Wallzustand VOR dem Kampf,
        # Staerke des Verteidigers, Forschung). Damit sagen Bericht und Buchung dieselbe Zahl.
        # `_beute` bleibt als reine Kapazitaetsrechnung stehen (eigene Wache in `test_boni`).
        import kampfbericht as _KB                                    # kein Zyklus: kampfbericht kennt kampf nicht
        beute_jetzt = _KB.beute_staffel(
            dict(geraet or {}), dict(vorraete or {}),
            wall_zustand_vor=wall_zustand,
            verteidiger_uebrig=sum(max(0, int(v)) for v in (verteidiger or {}).values()),
            forschung=forschung_angreifer)
        if beute_jetzt:
            result["beute"] = dict(beute_jetzt)
        ent, verl = _sieggeraete(verteidiger_karren, nahkampf_sequenzen, rng)
        if verteidiger_karren:
            result["geraete_erhalten_verteidiger"] = ent
            result["geraete_verloren_verteidiger"] = verl
    elif ausgang == "verteidiger":
        ent, verl = _sieggeraete(geraet, nahkampf_sequenzen, rng)
        if geraet:
            result["geraete_erhalten"] = ent
            result["geraete_verloren"] = verl
    logs.append(f"Ausgang: {ausgang}; Nahkampf-Sequenzen: {nahkampf_sequenzen}")
    return fertig(ausgang)


# --------------------------------------------------------------------------------------------
# Was hier NICHT aus der Quelle stammt - jede Zahl mit Ort und Grund (Befunde der externen
# Gegenpruefung vom 31.10.2026, Nr. 9/10/11; vorher standen diese Werte unkommentiert im Code).
# --------------------------------------------------------------------------------------------

def vorschlaege() -> Dict[str, Dict[str, str]]:
    """Selbst gesetzte Werte des Kampfmodells - nichts davon steht so in einer Quelle."""
    return {
        "mauerabzug": {
            "wert": "5 Prozentpunkte Fernkampf-Abzug je Wallstufe, gewichtet mit dem Wallzustand "
                    "(abzug = 0.05 * stufe * zustand/100)",
            "grund": "das Forum nennt einen Mauerabzug, aber KEINE Formel; die lineare "
                     "Interpolation ist eine Auslegung",
            "status": "VORSCHLAG",
            "stelle": "fuehre_schlacht, Zeile mit 'abzug = 0.05 * stufe'",
        },
        "turmschutz": {
            "wert": "ein Belagerungsturm schützt 10, ein Großer 30 Nahkämpfer des Angreifers",
            "grund": "das Forum nennt 'Schutz in Türmen' ohne Zahl und ohne Bezugsgröße "
                     "(Prozent oder Stückzahl) - hier als Stückzahl gedeutet",
            "status": "VORSCHLAG",
            "stelle": "fuehre_schlacht, Block 'Schutz in Türmen'",
        },
        "rueckzug_rundung": {
            "wert": "20 Prozent der URSPRUENGLICHEN angreifenden Schützen je Vorrunde, aufgerundet "
                    "(math.ceil)",
            "grund": "das Forum nennt '20 Prozent' je Sequenz, aber keine Rundung und keine "
                     "Bezugsbasis",
            "status": "VORSCHLAG",
            "stelle": "fuehre_schlacht, 'rueckzug_je_runde = math.ceil(...)'",
        },
        "kampfwert_spannen": {
            "wert": "PROFILE-Spannen (z. B. Kämpfer 4-22) aus 'WeitereWerteKampfsystem'",
            "grund": "die ältere Forumstabelle nennt 2-20; der Konflikt ist als Registerpunkt 40 "
                     "geführt, die neuere Tabelle gewinnt (E1)",
            "status": "ZUSAMMENFUEHRUNG",
            "stelle": "PROFILE (Modulkopf)",
        },
        "beute_anteil": {
            "wert": "gestaffelt 10/30/60/100 Prozent nach Wallzustand und ueberlebenden Verteidigern",
            "grund": "das Original kennt nur '100 Prozent, begrenzt durch die Karrenladung'; die "
                     "Staffelung ist Daniels Entscheidung E4 (Hausregel, bewusste Abweichung)",
            "status": "VORSCHLAG",
            "stelle": "kampfbericht.BEUTE_STAFFEL_PROZENT",
        },
    }
