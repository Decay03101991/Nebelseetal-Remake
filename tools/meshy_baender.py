# -*- coding: utf-8 -*-
"""Zierbaender aus der Meshy-Lieferung schneiden: sechs Kopfbänder und die Ressourcenleiste.

Befund 01.12.2026: geliefert sind `head_<volk>.png` und `band_header_neutral.png` als 1536 x 864,
`bar_res_elements.png` als 1536 x 864 - also **16:9-Bilder**, in denen das eigentliche Band nur ein
waagerechter Streifen zwischen grauem Studiogrund ist. Das Spiel braucht 780 x 150 (Kopfband) bzw.
16 x 34 + 64 x 34 + 16 x 34 (Ressourcenleiste, neun Schnitt).

Dieses Werkzeug
1. findet den Bandstreifen (Zeilen, die sich vom Grund unterscheiden),
2. schneidet ihn aus und rechnet ihn auf die Spielmasse,
3. zerlegt die Ressourcenleiste in linkes Ende, Mittelkachel und rechtes Ende,
4. schreibt die Ergebnisse nach `assets/meshy_20261130/baender/` und misst sie nach.
"""
from __future__ import annotations

import json
import os

from PIL import Image

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.path.join(WURZEL, "archiv", "eingaben", "20261130_meshy_bildassets", "masters")
ZIEL = os.path.join(WURZEL, "assets", "meshy_20261130", "baender")
BERICHT = os.path.join(WURZEL, "docs", "meshy_baender.json")

KOPFBAND = (780, 150)          # PORTAL_KOPFBAND_MASSE im Spiel
LEISTE_ENDE = (16, 34)
LEISTE_MITTE = (64, 34)


def bandbereich(bild: Image.Image) -> tuple:
    """(oben, unten) des Bandstreifens: Zeilen, in denen mehr als 2 Prozent vom Grund abweichen."""
    rgb = bild.convert("RGB")
    w, h = rgb.size
    grund = rgb.getpixel((2, 2))
    px = rgb.load()
    zeilen = []
    for y in range(h):
        anders = 0
        for x in range(0, w, 4):
            p = px[x, y]
            if max(abs(p[0] - grund[0]), abs(p[1] - grund[1]), abs(p[2] - grund[2])) > 26:
                anders += 1
        if anders > (w // 4) * 0.02:
            zeilen.append(y)
    if not zeilen:
        return 0, h
    return zeilen[0], zeilen[-1] + 1


def grund_weg(bild: Image.Image, schwelle: int = 16) -> Image.Image:
    """Den grauen Studiogrund von den Raendern wegnehmen (wie bei den Wappen)."""
    from PIL import ImageDraw
    rgb = bild.convert("RGB").copy()
    marke = (255, 0, 255)
    w, h = rgb.size
    for x in range(0, w, 5):
        for y in (1, h - 2):
            if rgb.getpixel((x, y)) != marke:
                ImageDraw.floodfill(rgb, (x, y), marke, thresh=schwelle)
    for y in range(0, h, 5):
        for x in (1, w - 2):
            if rgb.getpixel((x, y)) != marke:
                ImageDraw.floodfill(rgb, (x, y), marke, thresh=schwelle)
    alpha = Image.new("L", (w, h), 255)
    ap, rp = alpha.load(), rgb.load()
    for yy in range(h):
        for xx in range(w):
            if rp[xx, yy] == marke:
                ap[xx, yy] = 0
    ergebnis = bild.convert("RGBA").copy()
    ergebnis.putalpha(alpha)
    return ergebnis


def schneiden(name: str, zielmass: tuple, bericht: list) -> str:
    """Band aus dem Master schneiden und auf das Zielmass bringen."""
    quelle = os.path.join(MASTER, name)
    if not os.path.exists(quelle):
        return ""
    roh = Image.open(quelle).convert("RGB")
    oben, unten = bandbereich(roh)
    band = roh.crop((0, oben, roh.size[0], unten))
    band = grund_weg(band)                       # graue Platte weg, Band bleibt
    bbox = band.getchannel("A").getbbox()
    if bbox:
        band = band.crop(bbox)                   # auf das Band beschneiden
    fein = band.resize(zielmass, Image.LANCZOS)
    os.makedirs(ZIEL, exist_ok=True)
    ziel = os.path.join(ZIEL, name)
    fein.save(ziel, "PNG", optimize=True)
    bericht.append({"datei": name, "master": list(roh.size), "band": [0, oben, roh.size[0], unten],
                    "bandhoehe_master": unten - oben, "ziel": list(zielmass)})
    print("%-28s Band %4d Zeilen von %4d -> %s" % (name, unten - oben, roh.size[1], zielmass))
    return ziel


def leiste(bericht: list) -> None:
    """Die Ressourcenleiste in drei Stuecke: linkes Ende, Mittelkachel, rechtes Ende."""
    quelle = os.path.join(MASTER, "bar_res_elements.png")
    if not os.path.exists(quelle):
        return
    roh = Image.open(quelle).convert("RGB")
    oben, unten = bandbereich(roh)
    band = roh.crop((0, oben, roh.size[0], unten))
    b, h = band.size
    ende = int(b * 0.06)                       # sechs Prozent je Seite als Endstueck
    stuecke = {
        "bar_res_left.png": band.crop((0, 0, ende, h)),
        "bar_res_middle.png": band.crop((ende, 0, b - ende, h)),
        "bar_res_right.png": band.crop((b - ende, 0, b, h)),
    }
    masse = {"bar_res_left.png": LEISTE_ENDE, "bar_res_middle.png": LEISTE_MITTE,
             "bar_res_right.png": LEISTE_ENDE}
    os.makedirs(ZIEL, exist_ok=True)
    for name, stueck in stuecke.items():
        fein = stueck.resize(masse[name], Image.LANCZOS)
        fein.save(os.path.join(ZIEL, name), "PNG", optimize=True)
        bericht.append({"datei": name, "aus": "bar_res_elements.png", "band": [0, oben, roh.size[0], unten],
                        "quelle": list(stueck.size), "ziel": list(masse[name])})
        print("%-28s %-12s -> %s" % (name, stueck.size, masse[name]))


def main() -> int:
    bericht = []
    for name in ("head_menschlich.png", "head_zwergisch.png", "head_elfisch.png",
                 "head_trolle.png", "head_ghule.png", "head_gnome.png",
                 "band_header_neutral.png"):
        schneiden(name, KOPFBAND, bericht)
    leiste(bericht)
    with open(BERICHT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(bericht, f, ensure_ascii=False, indent=1)
    print("Bericht:", BERICHT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
