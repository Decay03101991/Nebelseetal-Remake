# -*- coding: utf-8 -*-
"""Die sechs Wappenschilder (crest_*) freistellen und lesbar verkleinern.

Befund 01.12.2026: die Lieferung hat einen gleichmaessigen grauen Studiogrund (Messung: 100 Prozent der
Randpixel liegen innerhalb von +-10 Stufen um die Randfarbe). Der erste Aufbereitungslauf stellte
NICHT frei, weil er nur den exakten Farbwert zaehlte (Anteil 0,12 bis 0,24) - bei einem gerenderten
Bild rauscht der Grund leicht. Hier wird mit Toleranz geflutet, dann auf das Motiv beschnitten und
verkleinert; der Grund liegt damit nicht mehr als graue Platte hinter dem Schild.

Ergebnis: assets/meshy_20261130/wappen/<name>.png (128 x 128, Alpha) und ein Vergleichsbogen.
"""
from __future__ import annotations

import json
import os

from PIL import Image, ImageDraw

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.path.join(WURZEL, "archiv", "eingaben", "20261130_meshy_bildassets", "masters")
ZIEL = os.path.join(WURZEL, "assets", "meshy_20261130", "wappen")
BERICHT = os.path.join(WURZEL, "docs", "meshy_wappen.json")
BOGEN = os.path.join(WURZEL, "docs", "wappen_vergleich_20261201.png")
KANTE = 128
TOLERANZ = 14


def freistellen(bild: Image.Image, schwelle: int = TOLERANZ):
    """Grund von den Raendern aus wegnehmen; gibt (RGBA-Bild, Anteil durchsichtig) zurueck."""
    rgb = bild.convert("RGB").copy()
    marke = (255, 0, 255)
    w, h = rgb.size
    for x in range(0, w, 6):
        for y in (1, h - 2):
            if rgb.getpixel((x, y)) != marke:
                ImageDraw.floodfill(rgb, (x, y), marke, thresh=schwelle)
    for y in range(0, h, 6):
        for x in (1, w - 2):
            if rgb.getpixel((x, y)) != marke:
                ImageDraw.floodfill(rgb, (x, y), marke, thresh=schwelle)
    alpha = Image.new("L", (w, h), 255)
    ap, rp = alpha.load(), rgb.load()
    weg = 0
    for y in range(h):
        for x in range(w):
            if rp[x, y] == marke:
                ap[x, y] = 0
                weg += 1
    ergebnis = bild.convert("RGBA").copy()
    ergebnis.putalpha(alpha)
    return ergebnis, weg / float(w * h)


def auf_motiv(im: Image.Image, rand: float = 0.04) -> Image.Image:
    """Auf das Motiv beschneiden (Alpha-Bounding-Box) und quadratisch mit Rand auffuellen."""
    bbox = im.getchannel("A").getbbox()
    if not bbox:
        return im
    x0, y0, x1, y1 = bbox
    seite = max(x1 - x0, y1 - y0)
    seite = int(seite * (1 + 2 * rand))
    mx, my = (x0 + x1) // 2, (y0 + y1) // 2
    links, oben = mx - seite // 2, my - seite // 2
    return im.crop((links, oben, links + seite, oben + seite))


def main() -> int:
    os.makedirs(ZIEL, exist_ok=True)
    bericht = []
    vorschau = []
    for name in sorted(os.listdir(MASTER)):
        if not name.startswith("crest_") or not name.endswith(".png"):
            continue
        quelle = os.path.join(MASTER, name)
        roh = Image.open(quelle).convert("RGBA")
        frei, weg = freistellen(roh)
        motiv = auf_motiv(frei)
        klein = motiv.resize((KANTE, KANTE), Image.LANCZOS)
        klein.save(os.path.join(ZIEL, name), "PNG", optimize=True)
        mini = klein.resize((40, 40), Image.LANCZOS)
        vorschau.append((name, klein, mini))
        bericht.append({"datei": name, "master": list(roh.size), "durchsichtig": round(weg, 3),
                        "motiv_kante": motiv.size[0], "ziel": KANTE,
                        "alpha_extrema": list(klein.getchannel("A").getextrema())})
        print("%-26s Grund weg %4.1f %%  Motivkante %4d px -> %d px  Alpha %s" % (
            name, weg * 100, motiv.size[0], KANTE, klein.getchannel("A").getextrema()))

    # Vergleichsbogen: neu bei 128, neu bei 40, alt daneben
    ALT = {"crest_menschlich.png": "assets/icons/wappen/wappen_04.png",
           "crest_zwergisch.png": "assets/icons/wappen/wappen_10.png",
           "crest_elfisch.png": "assets/wappen/elfen_wappen.png",
           "crest_trolle.png": "assets/icons/wappen/wappen_08.png",
           "crest_ghule.png": "assets/icons/wappen/wappen_02.png",
           "crest_gnome.png": "assets/icons/wappen/wappen_05.png"}
    zelle = 150
    bogen = Image.new("RGB", (zelle * 4, zelle * len(vorschau) + 24), (26, 18, 20))
    d = ImageDraw.Draw(bogen)
    d.text((8, 6), "alt  |  neu freigestellt 128 | neu bei 40 px | neu 40 px auf hellem Grund",
           fill=(230, 210, 160))
    for i, (name, gross, mini) in enumerate(vorschau):
        y = 24 + i * zelle
        felder = []
        alt = ALT.get(name)
        if alt and os.path.exists(os.path.join(WURZEL, alt)):
            a = Image.open(os.path.join(WURZEL, alt)).convert("RGBA")
            a.thumbnail((KANTE, KANTE), Image.LANCZOS)
            felder.append(a)
        else:
            felder.append(None)
        felder.append(gross)
        felder.append(mini)
        for spalte, bild in enumerate(felder):
            grund = (26, 18, 20) if spalte < 3 else (200, 200, 195)
            kachel = Image.new("RGBA", (zelle - 6, zelle - 6), grund + (255,))
            if bild is not None:
                kachel.alpha_composite(bild, ((zelle - 6 - bild.size[0]) // 2,
                                              (zelle - 6 - bild.size[1]) // 2))
            bogen.paste(kachel.convert("RGB"), (spalte * zelle + 3, y + 3))
        d.text((6, y + zelle - 14), name.replace("crest_", "").replace(".png", ""), fill=(210, 190, 150))
    # vierte Spalte: 40 px auf hellem Grund, damit der Rand sichtbar wird
    for i, (name, gross, mini) in enumerate(vorschau):
        y = 24 + i * zelle
        kachel = Image.new("RGBA", (zelle - 6, zelle - 6), (205, 203, 198, 255))
        kachel.alpha_composite(mini, ((zelle - 6 - 40) // 2, (zelle - 6 - 40) // 2))
        bogen.paste(kachel.convert("RGB"), (3 * zelle + 3, y + 3))
    bogen.save(BOGEN)
    with open(BERICHT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(bericht, f, ensure_ascii=False, indent=1)
    print("Bogen:", BOGEN)
    print("Bericht:", BERICHT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
