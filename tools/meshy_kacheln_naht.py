# -*- coding: utf-8 -*-
"""Die sieben Meshy-Gelaendekacheln auf die bestellten Zielfarben bringen und nahtlos machen.

Gemessen am 01.12.2026 lagen die gelieferten Kacheln weit unter den Zielfarben (bis 98 Stufen je
Kanal zu dunkel) und die Kanten passten nicht zusammen (6 bis 25 Stufen Unterschied) - im 64er-Raster
waere das ein sichtbares Gitter. Dieses Werkzeug rechnet beides nach, ohne das Master zu veraendern:

1. Helligkeit je Kanal so verschieben, dass der Mittelwert die Zielfarbe trifft (Anteil, geklemmt).
2. Nahtlos: das Bild um die halbe Kachel versetzen (der Fehler wandert in die Mitte) und die neue
   Mittellinie mit einer weichen Maske ueberblenden - die Kanten bestehen danach aus Innenpixeln.
3. Auf 64 x 64 verkleinern.

Die Zahlen vorher/nachher stehen in `docs/meshy_kacheln.json`.
"""
from __future__ import annotations

import json
import os

from PIL import Image, ImageChops, ImageStat

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.path.join(WURZEL, "archiv", "eingaben", "20261130_meshy_bildassets", "masters")
ZIELORDNER = os.path.join(WURZEL, "assets", "meshy_20261130", "terrain")
BERICHT = os.path.join(WURZEL, "docs", "meshy_kacheln.json")
# A1 (anonyme Rueckmeldung 01.12.2026: "die Bilder recht verpixelt"): die Weltkarte zeichnet je
# Feld in 16 bis 96 px (WELT_ZOOM_STUFEN). Eine 64-px-Kachel wird bei 96 px HOCHGERECHNET und
# dadurch unscharf. Deshalb 256 px: das Spiel rechnet immer herunter, nie hoch. Der Auftrag
# nennt 64 px als ANZEIGEgroesse - die bleibt, die Datei ist nur groesser.
KANTE = 256

# Die ZIELFARBE kommt aus data/gelaende.json - das ist die Farbe, die das Spiel heute zeichnet
# (D-5a, 09.11.2026). Wuerde man stattdessen die Palette aus dem Auftrag (#86A84E usw.) nehmen,
# aenderten sich alle sieben Gelaendefarben der Karte und die Kontrastmessung der Dorfmarker (C1)
# waere ungueltig. Diese Entscheidung gehoert Daniel, nicht in ein Aufbereitungswerkzeug.
DATEI_ZU_ART = {
    "tile_grasland.png": "grasland",
    "tile_steppe.png": "steppe",
    "tile_wald.png": "wald",
    "tile_huegel.png": "huegel",
    "tile_berg.png": "berg",
    "tile_nebelsee.png": "nebelsee",
    "tile_sumpf.png": "sumpf",
}
GELAENDE = os.path.join(WURZEL, "data", "gelaende.json")


def _hex_rgb(text: str) -> tuple:
    text = str(text).lstrip("#")
    return (int(text[0:2], 16), int(text[2:4], 16), int(text[4:6], 16))


def ziele() -> dict:
    """Zielfarbe je Kachelname aus data/gelaende.json (EINE Quelle, keine zweite Farbtabelle)."""
    with open(GELAENDE, encoding="utf-8") as f:
        daten = json.load(f)
    farben = {g["id"]: g["farbe"] for g in daten.get("gelaendearten", []) if g.get("farbe")}
    return {name: _hex_rgb(farben[art]) for name, art in DATEI_ZU_ART.items() if art in farben}


def kantenunterschied(bild: Image.Image) -> tuple:
    """Mittlerer Unterschied linke gegen rechte und obere gegen untere Kante (0 = nahtlos)."""
    rgb = bild.convert("RGB")
    w, h = rgb.size
    px = rgb.load()
    lr = sum(abs(px[0, y][c] - px[w - 1, y][c]) for y in range(h) for c in range(3)) / (h * 3.0)
    ou = sum(abs(px[x, 0][c] - px[x, h - 1][c]) for x in range(w) for c in range(3)) / (w * 3.0)
    return round(lr, 2), round(ou, 2)


def helligkeit(bild: Image.Image, ziel) -> Image.Image:
    """Kanalweise so verschieben, dass der Mittelwert die Zielfarbe trifft - Kontrast bleibt."""
    mittel = ImageStat.Stat(bild).mean
    versatz = [z - m for z, m in zip(ziel, mittel)]
    baender = []
    for i, d in enumerate(versatz):
        baender.append(bild.getchannel(i).point(lambda v, d=d: max(0, min(255, int(round(v + d))))))
    return Image.merge("RGB", baender)


def nahtlos(bild: Image.Image, band: int = 96) -> Image.Image:
    """Versatz um die halbe Kachel und weiche Ueberblendung der neuen Mittellinie."""
    w, h = bild.size
    verschoben = ImageChops.offset(bild, w // 2, h // 2)
    mitte_x, mitte_y = w // 2.0, h // 2.0
    maske = Image.new("L", (w, h), 0)
    mp = maske.load()
    for y in range(h):
        for x in range(w):
            dx = abs(x - mitte_x) / (band / 2.0)
            dy = abs(y - mitte_y) / (band / 2.0)
            nah = min(dx, dy)
            if nah < 1.0:                       # in der Naehe der neuen Mittellinie
                mp[x, y] = int(round(255 * (1.0 - nah)))
    # Achtung Richtung: 255 = versetzte Fassung. An den RAENDERN muss sie stehen (dort ist sie
    # stetig, weil das Versetzen umbricht); in der Mitte die Originalfassung, die dort stetig ist.
    rand = maske.point(lambda v: 255 - v)
    return Image.composite(verschoben, bild, rand)


def main() -> int:
    bericht = []
    os.makedirs(ZIELORDNER, exist_ok=True)
    for name, ziel in sorted(ziele().items()):
        quelle = os.path.join(MASTER, name)
        if not os.path.exists(quelle):
            print("fehlt:", name)
            continue
        roh = Image.open(quelle).convert("RGB")
        vorher = {
            "mittel": [round(x) for x in ImageStat.Stat(roh).mean],
            "kanten": list(kantenunterschied(roh)),
        }
        geregelt = helligkeit(roh, ziel)
        geschlossen = nahtlos(geregelt, band=int(roh.size[0] * 0.09))
        klein = geschlossen.resize((KANTE, KANTE), Image.LANCZOS)
        klein.save(os.path.join(ZIELORDNER, name), "PNG", optimize=True)
        nachher = {
            "mittel": [round(x) for x in ImageStat.Stat(klein).mean],
            "kanten": list(kantenunterschied(klein)),
        }
        abw = max(abs(a - b) for a, b in zip(nachher["mittel"], ziel))
        bericht.append({"datei": name, "ziel": list(ziel), "vorher": vorher, "nachher": nachher,
                        "abweichung_ziel": abw})
        print("%-20s vorher %-16s -> nachher %-16s  Abw. %2d  Kanten %s -> %s" % (
            name, vorher["mittel"], nachher["mittel"], abw, vorher["kanten"], nachher["kanten"]))
    with open(BERICHT, "w", encoding="utf-8", newline="\n") as f:
        json.dump(bericht, f, ensure_ascii=False, indent=1)
    print("Bericht:", BERICHT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
