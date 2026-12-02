# -*- coding: utf-8 -*-
"""Die 30 Stadt-Kulissen kleiner ablegen: PNG (2.246 KB) -> JPEG q88 (367 KB), Daniel 01.12.2026.

WARUM: die gelieferten Kulissen sind Fotos (Meshy-Renderings, 1142 x 1120 RGB). PNG speichert sie
verlustfrei, kostet aber 65 MB fuer 30 Bilder - die EXE wuchs dadurch von 87 auf 156 MB. JPEG ist
fuer Fotos das richtige Format; die Qualitaet 88 ist GEMESSEN, nicht geschaetzt: je Bild wird der
mittlere Farbfehler gegen das Original gerechnet und mitgeschrieben.

SICHERHEIT: die PNGs werden nicht geloescht, sondern nach
`archiv/eingaben/20261130_meshy_bildassets/kulissen_gross/` verschoben (Daniel: nichts vernichten).
Die Master liegen ohnehin in `archiv/eingaben/20261130_meshy_bildassets/masters/`.

Aufruf:
    python -X utf8 tools/meshy_kulissen_klein.py --pruefen     # nur messen, nichts aendern
    python -X utf8 tools/meshy_kulissen_klein.py               # umwandeln und verschieben
Bericht: docs/meshy_kulissen_klein.json
"""
from __future__ import annotations

import json
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STADT = os.path.join(ROOT, "assets", "meshy_20261130", "stadt")
ARCHIV = os.path.join(ROOT, "archiv", "eingaben", "20261130_meshy_bildassets", "kulissen_gross")
BERICHT = os.path.join(ROOT, "docs", "meshy_kulissen_klein.json")
QUALITAET = 95          # 02.12.2026: q88 gemessen (33,8 dB PSNR an einer Probe) und verworfen


def fehler_messen(a, b) -> dict:
    """Mittlerer und groesster Farbfehler je Kanal (0..255) - die Messung statt eines Gefuehls."""
    from PIL import ImageChops, ImageStat

    if a.size != b.size:
        return {"masse_gleich": False}
    diff = ImageChops.difference(a, b)
    mittel = ImageStat.Stat(diff).mean
    extrem = diff.getextrema()
    return {
        "masse_gleich": True,
        "mittel_je_kanal": [round(v, 2) for v in mittel],
        "max_je_kanal": [int(e[1]) for e in extrem],
    }


def main(argv) -> int:
    global QUALITAET
    pruefen = "--pruefen" in argv
    for i, a in enumerate(argv):                      # --qualitaet N ueberschreibt die Vorgabe
        if a == "--qualitaet" and i + 1 < len(argv):
            QUALITAET = int(argv[i + 1])
    from PIL import Image

    if not os.path.isdir(STADT):
        print("Ordner fehlt:", STADT)
        return 2
    pngs = sorted(n for n in os.listdir(STADT) if n.lower().endswith(".png"))
    if not pngs:
        print("keine PNG-Kulissen mehr - schon umgestellt? (JPEG:", 
              len([n for n in os.listdir(STADT) if n.lower().endswith(".jpg")]), ")")
        return 0

    zeilen = []
    summe_vorher = summe_nachher = 0
    groesster_fehler = 0.0
    for name in pngs:
        quelle = os.path.join(STADT, name)
        ziel = os.path.join(STADT, os.path.splitext(name)[0] + ".jpg")
        groesse_vorher = os.path.getsize(quelle)
        with Image.open(quelle) as roh:
            bild = roh.convert("RGB")
        if pruefen:
            import io

            puffer = io.BytesIO()
            bild.save(puffer, "JPEG", quality=QUALITAET, optimize=True)
            groesse_nachher = len(puffer.getvalue())
            puffer.seek(0)
            with Image.open(puffer) as zurueck:
                fehler = fehler_messen(bild, zurueck.convert("RGB"))
        else:
            bild.save(ziel, "JPEG", quality=QUALITAET, optimize=True)
            groesse_nachher = os.path.getsize(ziel)
            with Image.open(ziel) as zurueck:
                fehler = fehler_messen(bild, zurueck.convert("RGB"))
        summe_vorher += groesse_vorher
        summe_nachher += groesse_nachher
        if fehler.get("mittel_je_kanal"):
            groesster_fehler = max(groesster_fehler, max(fehler["mittel_je_kanal"]))
        zeilen.append({
            "datei": name,
            "jpg": os.path.splitext(name)[0] + ".jpg",
            "vorher_byte": groesse_vorher,
            "nachher_byte": groesse_nachher,
            "faktor": round(groesse_vorher / max(1, groesse_nachher), 2),
            "fehler": fehler,
        })
        if not pruefen:
            os.makedirs(ARCHIV, exist_ok=True)
            shutil.move(quelle, os.path.join(ARCHIV, name))

    bericht = {
        "stand": "2026-12-02",
        "zweck": "Stadt-Kulissen von PNG auf JPEG q88 verkleinert (Daniel 01.12.2026: kulissen verkleinern).",
        "qualitaet": QUALITAET,
        "pruefung": "je Bild mittlerer und groesster Farbfehler gegen das PNG gerechnet",
        "anzahl": len(zeilen),
        "vorher_byte": summe_vorher,
        "nachher_byte": summe_nachher,
        "gespart_byte": summe_vorher - summe_nachher,
        "gespart_mb": round((summe_vorher - summe_nachher) / 1048576, 1),
        "groesster_mittlerer_kanalfehler": groesster_fehler,
        "png_ablage": os.path.relpath(ARCHIV, ROOT).replace("\\", "/"),
        "bilder": zeilen,
    }
    with open(BERICHT, "w", encoding="utf-8") as fh:
        json.dump(bericht, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    print("Qualitaet:", QUALITAET)
    print("Bilder:", len(zeilen), "| vorher:", round(summe_vorher / 1048576, 1), "MB",
          "| nachher:", round(summe_nachher / 1048576, 1), "MB",
          "| gespart:", round((summe_vorher - summe_nachher) / 1048576, 1), "MB",
          "| groesster mittlerer Kanalfehler:", round(groesster_fehler, 2))
    print("Bericht:", os.path.relpath(BERICHT, ROOT))
    if pruefen:
        print("--pruefen: nichts geschrieben ausser dem Bericht")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
