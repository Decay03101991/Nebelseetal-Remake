# -*- coding: utf-8 -*-
"""Neue Meshy-Designs (Lieferung 30.11./01.12.2026) - EINE Stelle, die sagt, welche Bilddatei gilt.

Die Bilder liegen in Spielgroesse unter `assets/meshy_20261130/<gruppe>/` und - wo der Grund
messbar eine Flaeche war - zusaetzlich freigestellt unter `assets/meshy_20261130/clean/<gruppe>/`.
Die freigestellte Fassung hat Vorrang, wie bei `assets/icons/clean/` (gleiche Regel, gleicher Grund:
Transparenz auf dunklem UI).

Der Schalter steht in `data/meshy_designs.json`. Ist er aus oder fehlt die Datei, bleibt alles beim
alten Bild - das Spiel laeuft unveraendert. Kein Bildpfad wird erfunden: fehlt die Datei, kommt der
alte Pfad zurueck.

Zuordnung der Namen: das Spiel nennt Einheiten und Waren deutsch mit Umlauten ("Kurzbogenschütze",
"Zweihänder"), Meshy liefert ASCII ("kurzbogenschuetze", "zweihaender"). Uebersetzt wird hier,
einmal, mit einer festen Tabelle - nicht in jeder Anzeige neu.
"""
from __future__ import annotations

import json
import os

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BILDER = os.path.join(WURZEL, "assets", "meshy_20261130")
SCHALTER = os.path.join(WURZEL, "data", "meshy_designs.json")

_UMLAUTE = {"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "ae", "Ö": "oe", "Ü": "ue", "ß": "ss"}

# Fraktionen, wie das Spiel sie nennt -> Namensstamm der Meshy-Dateien
FRAKTIONEN = {
    "menschlich": "menschlich",
    "zwergisch": "zwergisch",
    "elfisch": "elfisch",
    "Trolle": "trolle",
    "trolle": "trolle",
    "Ghule": "ghule",
    "ghule": "ghule",
    "Gnome": "gnome",
    "gnome": "gnome",
}


def stamm(name: str) -> str:
    """'Kurzbogenschütze' -> 'kurzbogenschuetze'; 'Große Handelskarawane' -> 'grosse_handelskarawane'."""
    text = str(name or "")
    for zeichen, ersatz in _UMLAUTE.items():
        text = text.replace(zeichen, ersatz)
    return text.strip().lower().replace(" ", "_").replace("-", "_")


def _schalter() -> dict:
    try:
        with open(SCHALTER, encoding="utf-8") as f:
            daten = json.load(f)
    except (OSError, ValueError):
        return {}
    return daten if isinstance(daten, dict) else {}


def aktiv(kategorie: str) -> bool:
    """Ist die Kategorie eingeschaltet? Fehlt der Schalter, gilt AUS."""
    daten = _schalter()
    if not daten.get("aktiv"):
        return False
    kategorien = daten.get("kategorien") or {}
    return bool(kategorien.get(kategorie))


def _pfad(gruppe: str, datei: str) -> str:
    """Pfad zur Bilddatei, freigestellte Fassung zuerst; '' wenn keine da ist."""
    name = datei if datei.lower().endswith(".png") else datei + ".png"
    for ordner in (os.path.join("clean", gruppe), gruppe):
        pfad = os.path.join(BILDER, ordner, name)
        if os.path.exists(pfad):
            return os.path.relpath(pfad, WURZEL).replace(os.sep, "/")
    return ""


# Daniels Entscheidung 01.12.2026: das Bild zeigt einen Gaukler ("das bild stellt zwar einen gaukler
# dar, ein gauner stellt aber auch dar was noetig ist zum betruegen usw") - das Gauklerbild gilt
# darum fuer die Einheit GAUNER. Die Datei behaelt ihren Namen (icon_unit_gaukler), die Zuordnung
# steht hier und nicht in einer umbenannten Kopie: so bleibt belegbar, welches Bild woher kommt.
ALIASE = {"Gauner": "Gaukler"}


def ware_icon(name: str, alt: str = "") -> str:
    """Warenbild: 'Schwert' -> 'assets/meshy_20261130/…/icon_goods_schwert.png' (sonst alt)."""
    if not aktiv("waren"):
        return alt
    return _pfad("waren", "icon_goods_" + stamm(name)) or alt


# Die 25 Fraktions-Einheiten (Nachlauf) tragen im Dateinamen ein ANDERES Volkskuerzel als die
# Fraktionsnamen des Spiels: zwergisch -> zwerg, Trolle -> troll, Ghule -> ghul, Gnome -> gnome.
VOLK_PRAEFIX = {"zwergisch": "zwerg", "elfisch": "elfisch", "Trolle": "troll", "Ghule": "ghul",
                "Gnome": "gnome"}


def einheiten_icon(name: str, alt: str = "", volk: str = "") -> str:
    """Einheitenbild; mit `volk` die Fraktions-Fassung (icon_unit_zwerg_…), sonst die neutrale.

    Fehlt die Fraktionsfassung (z. B. fuer die Menschen, die im Nachlauf keine bekommen haben),
    kommt die neutrale zurueck - nie ein erfundenes Bild.
    """
    if not aktiv("einheiten"):
        return alt
    name = ALIASE.get(str(name), name)
    praefix = VOLK_PRAEFIX.get(str(volk or "").strip(), "")
    if praefix:
        treffer = _pfad("einheiten_fraktion", "icon_unit_" + praefix + "_" + stamm(name))
        if treffer:
            return treffer
    teil = ""
    return _pfad("einheiten" if not volk else "einheiten_fraktion", "icon_unit_" + teil + stamm(name)) or alt


def wappen(fraktion: str, alt: str = "") -> str:
    """Wappenschild einer Fraktion (crest_…). Marker (mark_…) bleiben vorerst unbenutzt."""
    if not aktiv("wappen"):
        return alt
    stamm_volk = FRAKTIONEN.get(str(fraktion))
    if not stamm_volk:
        return alt
    return _pfad("wappen", "crest_" + stamm_volk) or alt


# Menuepunkte des Spiels -> Motiv der gelieferten icon_menu_*-Reihe. Nur die Punkte, fuer die es ein
# Bild gibt; alles andere behaelt sein bisheriges Symbol (kein Bild erfunden).
MENUE = {
    "Übersicht": "overview",
    "Uebersicht": "overview",
    "Siedlung": "settlement",
    "Lager": "settlement",
    "Dorfzentrum": "village_centre",
    "Kaserne": "barracks",
    "Marktplatz": "market",
    "Gilde": "guild",
    "Portal": "portal",
    "Diplomatie": "diplomacy",
    "Forschung": "research",
}


def menue_icon(punkt: str, alt: str = "") -> str:
    """Menue-Icon zu einem Menuepunkt - '' wenn keins geliefert oder der Schalter aus ist."""
    if not aktiv("menue"):
        return alt
    motiv = MENUE.get(str(punkt or ""))
    if not motiv:
        return alt
    return _pfad("menue", "icon_menu_" + motiv) or alt


def kachel_textur(art: str) -> str:
    """Gelaendekachel als Bilddatei (tile_<art>.png) - '' wenn die Kacheln aus sind.

    Die Kacheln sind auf die SPIEL-Farben aus `data/gelaende.json` gerechnet (±1 Stufe) und
    nahtlos (tools/meshy_kacheln_naht.py), damit die Karte ihre Lesbarkeit behaelt.
    """
    if not aktiv("kacheln"):
        return ""
    return _pfad("terrain", "tile_" + stamm(art))


def marker(fraktion: str, alt: str = "") -> str:
    """Dorfmarker-Silhouette (mark_…) - getrennt schaltbar, weil sie die Karte veraendert."""
    if not aktiv("marker"):
        return alt
    stamm_volk = FRAKTIONEN.get(str(fraktion))
    if not stamm_volk:
        return alt
    return _pfad("marker", "mark_" + stamm_volk) or alt
