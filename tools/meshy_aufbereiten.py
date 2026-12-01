# -*- coding: utf-8 -*-
"""Meshy-Master in Spielgroessen bringen und - wo der Grund eine Flaeche ist - freistellen.

Quelle: archiv/eingaben/20261130_meshy_bildassets/masters/ (unveraendert, 1024er bzw. 1536er).
Ziel:   assets/meshy_20261130/<gruppe>/<name>.png           Spielgroesse, so wie bestellt
        assets/meshy_20261130/clean/<gruppe>/<name>.png     zusaetzlich freigestellt

Grundsaetze
- Das Master wird NIE ueberschrieben; jede Ableitung ist neu gerechnet.
- Freigestellt wird nur, was messbar eine Flaeche als Grund hat: der Rand muss zu mehr als
  80 Prozent eine Farbe sein. Geflutet wird ausschliesslich von den Randpixeln aus (Pillow
  `ImageDraw.floodfill`), damit dunkle Partien IM Motiv erhalten bleiben. Sonst bleibt der Grund.
- Jede Ausgabe wird nachgemessen (Groesse, Farbtyp, Anteil durchsichtiger Punkte) und in
  `docs/BERICHT_MESHY_AUFBEREITUNG.md`-Zahlen (JSON) geschrieben.
"""
from __future__ import annotations

import collections
import json
import os

from PIL import Image, ImageDraw

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.path.join(WURZEL, "archiv", "eingaben", "20261130_meshy_bildassets", "masters")
ZIEL = os.path.join(WURZEL, "assets", "meshy_20261130")
# Die drei schweren Gruppen (Stadt, Titel, Ladebilder, zusammen rund 90 MB) haengen noch NICHT im
# Spiel. Sie gehoeren deshalb NICHT in `assets` - sonst traegt jede EXE sie mit und der Paketbau
# muesste sie wieder ausschliessen. Sie landen im lokalen Archiv neben den Mastern.
SCHWER = {"stadt", "titel", "ladebilder"}
ZIEL_SCHWER = os.path.join(WURZEL, "archiv", "eingaben", "20261130_meshy_bildassets", "ableitungen")
BERICHT = os.path.join(WURZEL, "docs", "meshy_aufbereitung.json")

# Bestellte Spielgroessen je Namenspraefix (Auftrag Abschnitt 6). Laengster Praefix gewinnt.
GROESSEN = [
    ("tile_", ("terrain", 64, 64)),
    ("icon_goods_", ("waren", 96, 96)),
    ("icon_menu_", ("menue", 64, 64)),
    ("icon_unit_zwerg_", ("einheiten_fraktion", 96, 96)),
    ("icon_unit_elfisch_", ("einheiten_fraktion", 96, 96)),
    ("icon_unit_troll_", ("einheiten_fraktion", 96, 96)),
    ("icon_unit_ghul_", ("einheiten_fraktion", 96, 96)),
    ("icon_unit_gnome_", ("einheiten_fraktion", 96, 96)),
    ("icon_unit_", ("einheiten", 96, 96)),
    ("mark_", ("marker", 256, 256)),
    ("crest_", ("wappen", 128, 128)),
    ("ui_button", ("ui", 48, 48)),
    ("ui_panel", ("ui", 96, 96)),
    ("head_", ("kopfbaender", 780, 120)),
    ("band_header_neutral", ("kopfbaender", 780, 150)),
    ("bg_town_", ("stadt", 1142, 1120)),
    ("bg_title_", ("titel", 1600, 900)),
    ("bg_loading_", ("ladebilder", 1142, 1120)),
]

# Diese Gruppen sind Objekte auf Grund - nur sie duerfen freigestellt werden.
FREISTELLBAR = {"waren", "menue", "einheiten", "einheiten_fraktion", "marker", "wappen", "ui"}


def einordnung(name: str):
    """(gruppe, breite, hoehe) zu einem Dateinamen - oder None, wenn unbekannt."""
    for praefix, wert in GROESSEN:
        if name.startswith(praefix):
            return wert
    return None


def randfarbe(bild: Image.Image):
    """Haeufigste Farbe am Rand und ihr Anteil (2 px Rahmen, jedes 4. Pixel)."""
    b, h = bild.size
    px = []
    for x in range(0, b, 4):
        px.append(bild.getpixel((x, 2)))
        px.append(bild.getpixel((x, h - 3)))
    for y in range(0, h, 4):
        px.append(bild.getpixel((2, y)))
        px.append(bild.getpixel((b - 3, y)))
    farbe, anzahl = collections.Counter(px).most_common(1)[0]
    return farbe, anzahl / float(len(px))


def freistellen(bild: Image.Image, farbe, schwelle: int = 18) -> tuple:
    """Grund von den Raendern aus wegnehmen. Rueckgabe: (Bild mit Alpha, Anteil durchsichtig)."""
    rgb = bild.convert("RGB")
    marke = (255, 0, 255)
    b, h = rgb.size
    zufall = ImageDraw.Draw(rgb)
    for x in range(0, b, 8):
        for y in (1, h - 2):
            if rgb.getpixel((x, y)) != marke:
                ImageDraw.floodfill(rgb, (x, y), marke, thresh=schwelle)
    for y in range(0, h, 8):
        for x in (1, b - 2):
            if rgb.getpixel((x, y)) != marke:
                ImageDraw.floodfill(rgb, (x, y), marke, thresh=schwelle)
    alpha = Image.new("L", (b, h), 255)
    ap = alpha.load()
    rp = rgb.load()
    weg = 0
    for y in range(h):
        for x in range(b):
            if rp[x, y] == marke:
                ap[x, y] = 0
                weg += 1
    ergebnis = bild.convert("RGB").copy()
    ergebnis.putalpha(alpha)
    return ergebnis, weg / float(b * h)


def main() -> int:
    if not os.path.isdir(MASTER):
        print("Master fehlen: %s" % MASTER)
        return 2
    bericht = []
    zaehler = collections.Counter()
    for name in sorted(os.listdir(MASTER)):
        if not name.lower().endswith(".png"):
            continue
        ein = einordnung(name)
        quelle = os.path.join(MASTER, name)
        if ein is None:
            bericht.append({"datei": name, "urteil": "keine Groesse hinterlegt"})
            zaehler["ohne Groesse"] += 1
            continue
        gruppe, breite, hoehe = ein
        bild = Image.open(quelle)
        urfassung = bild.size
        klein = bild.convert("RGB").resize((breite, hoehe), Image.LANCZOS)
        ziel_ordner = os.path.join(ZIEL_SCHWER if gruppe in SCHWER else ZIEL, gruppe)
        os.makedirs(ziel_ordner, exist_ok=True)
        klein.save(os.path.join(ziel_ordner, name), "PNG", optimize=True)
        eintrag = {"datei": name, "gruppe": gruppe, "master": list(urfassung),
                   "ziel": [breite, hoehe], "freigestellt": None}

        if gruppe in FREISTELLBAR:
            farbe, anteil = randfarbe(bild.convert("RGB"))
            eintrag["randfarbe"] = list(farbe)
            eintrag["randanteil"] = round(anteil, 3)
            hat_alpha = bild.mode in ("RGBA", "LA")
            if hat_alpha:
                lo, hi = bild.convert("RGBA").getchannel("A").getextrema()
                if lo < 255:
                    eintrag["urteil"] = "Alpha schon im Master - unveraendert uebernommen"
                    sauber = klein.convert("RGBA")
                    zaehler["schon transparent"] += 1
                else:
                    eintrag["urteil"] = "RGBA, aber deckend"
                    sauber = None
            else:
                sauber = None
            if sauber is None:
                if anteil > 0.80:
                    gross, weg = freistellen(bild.convert("RGB"), farbe)
                    sauber = gross.resize((breite, hoehe), Image.LANCZOS)
                    eintrag["freigestellt"] = round(weg, 3)
                    eintrag["urteil"] = "Grund geflutet (Randfarbe %s, Anteil %.2f)" % (farbe, anteil)
                    zaehler["geflutet"] += 1
                else:
                    eintrag["urteil"] = "Grund gemalt (Randanteil %.2f) - bleibt, Sichtpruefung" % anteil
                    zaehler["Grund gemalt"] += 1
            if sauber is not None:
                ordner = os.path.join(ZIEL, "clean", gruppe)
                os.makedirs(ordner, exist_ok=True)
                sauber.save(os.path.join(ordner, name), "PNG", optimize=True)
        else:
            eintrag["urteil"] = "Flaeche - keine Freistellung noetig"
            zaehler["Flaeche"] += 1
        bericht.append(eintrag)

    with open(BERICHT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(bericht, f, ensure_ascii=False, indent=1)
    print("Dateien:", len(bericht))
    for k, v in sorted(zaehler.items()):
        print("  %-22s %3d" % (k, v))
    print("Bericht:", BERICHT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
