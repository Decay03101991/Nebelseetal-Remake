# -*- coding: ascii -*-
"""F-52: der Kopf der Siedlungskarte bleibt beim Rollen stehen (18.11.2026, Register 669).

Daniels Entscheidung vom 12.11.2026 (Register 538, F-52), woertlich: "Klebender Kopf: JA - der Kopf
der Siedlungskarte (Titel + Name, 60 px) bleibt beim Rollen stehen, der Rest rollt darunter".
Am 02.12.2026 hat er sie fuer die GESTAPELTE Fassung bestaetigt (Register 715).

Aufbau seit dem 03.12.2026 (Register 716): der Kopf ist eine EIGENE kleine Leinwand ueber dem
Rollkasten. Grund (gemessen): Tk zeichnet Canvas-FENSTER immer ueber allen Canvas-Elementen; im
selben Canvas schob sich die Bauauswahl beim Rollen ueber den Kopf, `tag_raise` half nicht.

Was diese Datei zusichert:
  1. RECHNUNG: die Mindesthoehe steht als Konstante (60 px) und ist an die Entscheidung gebunden.
  2. FENSTER: der Kopf hat eine deckende Unterlage im Ton E (Tag `klebekopf_unterlage`), traegt
     Titel und Name als Canvas-Texte und ist so hoch wie der gemessene Block.
  3. STAPEL: der Kopf liegt als Widget UEBER der Spalten-Leinwand (spaeter angelegt und geliftet).
  4. ROLLEN: nach `yview_moveto` ist der Inhalt gewandert, der Kopf steht an DERSELBEN Stelle -
     das ist die eigentliche Zusage.
  5. Der Kopf wird nicht abgeschnitten: die Hoehe ist der GEMESSENE Block, mindestens 60 px.

Aufruf: python -X utf8 tests/test_klebekopf_f52.py
"""
PRUEF_ART = "fenster+messen"
PRUEF_STUFE = 2
PRUEF_BETRIFFT = ['main:*']
PRUEF_DATEN = []
# --- Ende Pruefstand-Kopf -------------------------------------------------------

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import abschnitt, befund, bericht, check, flaeche_gross_genug, import_src, messwert

ROOT, SRC = import_src()
import main          # noqa: E402

NICHT_PRUEFBAR = []        # F8: zu kleines Fenster - Messlage statt Fehler


def _fenster():
    """Siedlung oeffnen und die Spalte bauen lassen; gibt (root, app) zurueck."""
    import tkinter as tk
    root = tk.Tk()
    root.geometry("1400x900+30+30")
    try:
        root.attributes("-alpha", 0.01)
    except Exception:  # noqa: BLE001
        pass
    root.update()
    app = main.NebelseetalApp(root)
    app._build_main_ui()
    app._erste_siedlung_gruenden()
    for _ in range(3):
        root.update()
        root.update_idletasks()
    if not flaeche_gross_genug(root, 1400, 900):      # F8: kleines Fenster ist kein Defekt
        NICHT_PRUEFBAR.append(1)
        return root, None
    app.spieler_fraktion = "elfisch"                  # Panorama wie im Normalbetrieb
    siedlung = next((s for s in app.state.settlements if getattr(s, "karte", None)), None)
    if siedlung is None:
        return root, None
    app._oeffne_siedlungskarte(siedlung)
    for _ in range(5):
        root.update()
        root.update_idletasks()
    return root, app


def rechnung():
    """1. Die Entscheidung steht im Code - als Konstante mit Zahl."""
    abschnitt("1. Die entschiedenen 60 px stehen als Konstante")
    hoehe = int(getattr(main, "SIEDLUNGS_KOPF_HOEHE", 0) or 0)
    check("SIEDLUNGS_KOPF_HOEHE ist 60 px (F-52)", hoehe == 60, str(hoehe))
    messwert("kopi_hoehe_entschieden", hoehe, "px")
    quelle = open(os.path.join(SRC, "main.py"), encoding="utf-8").read()
    check("die Konstante nennt die Entscheidung F-52", "F-52" in quelle)
    check("die Methode `_spalte_kopf_bauen` gibt es (eigene Kopf-Leinwand, Register 716)",
          hasattr(main.NebelseetalApp, "_spalte_kopf_bauen"))
    check("die Methode `_spalte_kopf_hoehe` gibt es (gemessene Hoehe)",
          hasattr(main.NebelseetalApp, "_spalte_kopf_hoehe"))


def fenster():
    """2 bis 5. Im echten Fenster: eigener Kopf, deckende Unterlage, bleibt beim Rollen stehen."""
    abschnitt("2. Im Fenster: der Kopf klebt ueber dem Rollkasten")
    root, app = _fenster()
    if NICHT_PRUEFBAR:
        befund("kleines Fenster - Klebekopf nicht pruefbar (F8) statt rot")
        root.destroy()
        return
    if app is None:
        befund("keine Siedlung mit Karte im Testaufbau")
        root.destroy()
        return
    kopf = getattr(app, "_kopf_leinwand", None)
    leinwand = getattr(app, "_spalte_leinwand", None)
    check("der Kopf ist eine EIGENE Leinwand ueber dem Rollkasten (Register 716)", kopf is not None)
    check("die Spalte ist eine Leinwand", leinwand is not None)
    if kopf is None or leinwand is None:
        root.destroy()
        return
    unterlage = list(kopf.find_withtag("klebekopf_unterlage"))
    check("der Kopf hat eine deckende Unterlage", len(unterlage) == 1, str(unterlage))
    hoehe = int(getattr(app, "_klebekopf_hoehe", 0) or 0)
    check("die Kopfhoehe ist gemessen und mindestens 60 px", hoehe >= 60, "%d px" % hoehe)
    messwert("kopf_hoehe_gemessen", hoehe, "px")
    check("die Kopf-Leinwand ist so hoch wie der gemessene Kopf",
          kopf.winfo_height() == hoehe, "%d gegen %d" % (kopf.winfo_height(), hoehe))
    if unterlage:
        oben, unten = kopf.coords(unterlage[0])[1], kopf.coords(unterlage[0])[3]
        check("die Unterlage ist so hoch wie der Kopf", int(unten - oben) == hoehe,
              "%d gegen %d" % (int(unten - oben), hoehe))
        fuellung = str(kopf.itemcget(unterlage[0], "fill"))
        check("die Unterlage ist deckend gefuellt (kein leerer Rand)", bool(fuellung), fuellung)
        messwert("kopf_unterlage_ton", fuellung, "hex")
    texte = [i for i in kopf.find_all() if kopf.type(i) == "text"]
    check("der Kopf traegt Titel und Name als Canvas-Texte", len(texte) >= 2, str(len(texte)))
    zusammen = " | ".join(kopf.itemcget(i, "text") for i in texte)
    check("der Titel 'Siedlungskarte' steht im Kopf", "Siedlungskarte" in zusammen,
          zusammen[:80])
    # 3. Der Stapel: der Kopf ist ein Geschwister der Leinwand und SPAETER angelegt (also oben).
    geschwister = [str(w) for w in kopf.master.winfo_children()]
    check("der Kopf liegt im Stapel UEBER der Spalten-Leinwand",
          str(kopf) in geschwister and str(leinwand) in geschwister
          and geschwister.index(str(kopf)) > geschwister.index(str(leinwand)),
          str(geschwister))
    check("der Kopf steht an der Oberkante des Rollkastens (gleiche y-Lage wie die Leinwand)",
          kopf.winfo_rooty() == leinwand.winfo_rooty(),
          "%d gegen %d" % (kopf.winfo_rooty(), leinwand.winfo_rooty()))
    # 4. Rollen und messen: der Inhalt wandert, der Kopf NICHT
    vorher_y = int(round(float(leinwand.canvasy(0))))
    kopf_vorher = kopf.winfo_rooty()
    leinwand.yview_moveto(0.6)
    for _ in range(4):
        root.update()
        root.update_idletasks()
    nachher_y = int(round(float(leinwand.canvasy(0))))
    check("der Inhalt ist wirklich gerollt (die Oberkante ist gewandert)",
          nachher_y > vorher_y + 20, "%d gegen %d" % (nachher_y, vorher_y))
    check("der Kopf steht nach dem Rollen an DERSELBEN Stelle",
          kopf.winfo_rooty() == kopf_vorher,
          "%d gegen %d" % (kopf.winfo_rooty(), kopf_vorher))
    check("der Kopf ist weiterhin zugeordnet (sichtbar)", bool(kopf.winfo_ismapped()),
          str(kopf.winfo_ismapped()))
    messwert("canvasy_nach_rollen", nachher_y, "px")
    # 5. Gegenprobe: andere Bloecke sind gewandert (nur der Kopf klebt)
    andere = [i for i in leinwand.find_all() if leinwand.type(i) == "text"]
    if andere:
        tiefen = [int(leinwand.bbox(i)[1]) for i in andere if leinwand.bbox(i)]
        check("mindestens ein anderer Block ist nach oben aus dem Bild gewandert "
              "(der Kopf ist der einzige, der klebt)",
              bool(tiefen) and min(tiefen) < nachher_y,
              "kleinster y %s, oben %d" % (min(tiefen) if tiefen else "-", nachher_y))
        messwert("anderer_block_y", min(tiefen) if tiefen else -1, "px")
    leinwand.yview_moveto(0.0)
    root.destroy()


if __name__ == "__main__":
    rechnung()
    fenster()
    sys.exit(bericht())
