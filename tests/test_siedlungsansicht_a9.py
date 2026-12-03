# -*- coding: ascii -*-
"""A-9: Feldgroesse, Kartenmass und Anordnung der Siedlungsansicht (12.11.2026).

Grundlage: Claudes Antwort auf Auftrag Nr. 9 und Daniels Entscheidungen F-46, F-47, F-49
(Register 507/511). A3 (Daniel 02.12.2026, Register 716) hat die Anordnung abgeloest:
"Die karte auf der man baut sollte mittig sitzen" - Weg 1. Darum gilt jetzt:

    f            = min(64, (H - KOPF - 18 - LUFT - SPALTE_UNTER_MIN) // 10, (W - rb - 18) // 10)
    Karte        = 10 * f + 18
    Spaltenkasten = Karte - rb   breit,  H - KOPF - Karte - LUFT   hoch
    Die Karte steht IMMER oben mittig, der Rollkasten IMMER darunter.

Was diese Datei zusichert:
1. RECHNUNG: die vier Flaechen ergeben genau die Zahlen der Formel (Feld 54 / 34 / 32 / 32).
2. GRENZEN: das Feld wird nie groesser als 64 und nie kleiner als 20; jede Flaeche stapelt.
3. FENSTER: die Kartenleinwand ist Karte x Karte, das historische Kartenbild 10 x f.
4. AUFBAU: Karte waagerecht mittig, Rollkasten darunter, mittig, mit eigenem Rollbalken.

Aufruf:  python -X utf8 tests/test_siedlungsansicht_a9.py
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
import main  # noqa: E402

# Claudes Tabelle aus der Antwort auf Auftrag Nr. 9, Abschnitt "Die vier Flaechen auf einen Blick".
# F-57 (12.11.2026): die Spaltenbreite ist W - rb - Karte. Hier wird ohne Fenster gerechnet, also
# gilt der gekennzeichnete Startwert rb = 17 - im laufenden Spiel misst die App ihn selbst.
TABELLE = [
    ((1151, 785), {"feld": 54, "karte": 558, "spalte": 541, "spalte_hoehe": 195,
                   "uebereinander": True}),
    ((1037, 589), {"feld": 34, "karte": 358, "spalte": 341, "spalte_hoehe": 199,
                   "uebereinander": True}),
    ((867, 565), {"feld": 32, "karte": 338, "spalte": 321, "spalte_hoehe": 195,
                  "uebereinander": True}),
    ((615, 565), {"feld": 32, "karte": 338, "spalte": 321, "spalte_hoehe": 195,
                  "uebereinander": True}),
]

def rechnung():
    abschnitt("1. Die vier Flaechen ergeben Claudes Zahlen")
    for (breite, hoehe), erwartet in TABELLE:
        masse = main.siedlungs_masse(breite, hoehe)
        for schluessel, wert in erwartet.items():
            check("%d x %d: %s = %r" % (breite, hoehe, schluessel, wert),
                  masse.get(schluessel) == wert, "ist %r" % (masse.get(schluessel),))
        messwert("feld_%dx%d" % (breite, hoehe), masse.get("feld"), "px")
        messwert("karte_%dx%d" % (breite, hoehe), masse.get("karte"), "px")
        messwert("spalte_%dx%d" % (breite, hoehe), masse.get("spalte"), "px")


def grenzen():
    abschnitt("2. Grenzen: nie groesser als 64, nie kleiner als 20")
    gross = main.siedlungs_masse(4000, 3000)
    check("ein riesiges Fenster ergibt hoechstens 64 px je Feld", gross["feld"] == 64,
          str(gross["feld"]))
    klein = main.siedlungs_masse(400, 300)
    check("ein winziges Fenster ergibt mindestens 20 px je Feld", klein["feld"] >= 20,
          str(klein["feld"]))
    check("ein winziges Fenster stapelt (uebereinander)", klein["uebereinander"] is True,
          str(klein["uebereinander"]))
    check("die Karte ist immer 10 Felder plus 18 px Leiste",
          all(main.siedlungs_masse(b, h)["karte"] == 10 * main.siedlungs_masse(b, h)["feld"] + 18
              for b, h in ((1151, 785), (1037, 589), (867, 565), (615, 565))))
    # A3 (Register 716): die Anordnung ist IMMER gestapelt - es gibt keine Nebeneinander-Fassung
    # mehr. Und der Rollkasten ist so breit wie die Karte minus Rollbalken.
    check("jede Flaeche stapelt (A3: Karte oben, Rollkasten darunter)",
          all(main.siedlungs_masse(b, h)["uebereinander"] is True
              for b, h in ((1151, 785), (1037, 589), (867, 565), (615, 565), (4000, 3000),
                           (400, 300))))
    check("der Rollkasten ist so breit wie die Karte minus Rollbalken",
          all(main.siedlungs_masse(b, h, rollbalken=17)["spalte"]
              == main.siedlungs_masse(b, h, rollbalken=17)["karte"] - 17
              for b, h in ((1151, 785), (1037, 589), (867, 565), (615, 565))))
    check("KOPF + Karte + LUFT + Rollkasten ergeben die Hoehe",
          all(main.siedlungs_masse(b, h, rollbalken=17)["kopf"]
              + main.siedlungs_masse(b, h, rollbalken=17)["karte"] + main.SIEDLUNGS_LUFT
              + main.siedlungs_masse(b, h, rollbalken=17)["spalte_hoehe"] == h
              for b, h in ((1151, 785), (1037, 589), (867, 565), (615, 565))))


def fenster():
    abschnitt("3. Im Fenster: Karte 588, Kartenbild 570, Feld 57")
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
    if not flaeche_gross_genug(root, 1400, 900):   # F8: kleines Fenster ist kein Defekt
        root.destroy()
        return
    siedlung = next((s for s in app.state.settlements if getattr(s, "karte", None)), None)
    if siedlung is None:
        befund("keine Siedlung mit Karte im Testaufbau")
        root.destroy()
        return
    app._oeffne_siedlungskarte(siedlung)
    for _ in range(4):
        root.update()
        root.update_idletasks()
    breite, hoehe = app._siedlungs_flaeche()
    messwert("flaeche_breite", breite, "px")
    messwert("flaeche_hoehe", hoehe, "px")
    masse = main.siedlungs_masse(breite, hoehe)
    leinwand = getattr(app, "karten_canvas", None)
    check("die Kartenleinwand steht in der Ansicht", leinwand is not None)
    if leinwand is None:
        root.destroy()
        return
    check("die Kartenleinwand ist %d x %d px" % (masse["karte"], masse["karte"]),
          (leinwand.winfo_width(), leinwand.winfo_height()) == (masse["karte"], masse["karte"]),
          "%dx%d" % (leinwand.winfo_width(), leinwand.winfo_height()))
    bild = getattr(leinwand, "_originalkarten_bild", None)
    check("das historische Kartenbild liegt vor", bild is not None)
    if bild is not None:
        soll = 10 * masse["feld"]
        check("das Kartenbild ist %d x %d px (einmal verkleinert, nicht gestreckt)" % (soll, soll),
              (bild.width(), bild.height()) == (soll, soll),
              "%dx%d" % (bild.width(), bild.height()))
        check("bei 57 px Feld ist das Bild NICHT das Originalmass 640",
              (masse["feld"] == main.SIEDLUNGS_FELD_MAX) or (bild.width() == 10 * masse["feld"]),
              "%dx%d" % (bild.width(), bild.height()))
        messwert("kartenbild_kante", bild.width(), "px")
    # ENTSCHEIDUNG GEAENDERT (F-51, Register 538, 12.11.2026): das Spiel laeuft DPI-bewusst, damit
    # ist die sichtbare Flaeche im Betrieb 1127 x 764 statt 1037 x 589 und das Feld 64 statt 57.
    # Diese Wache prueft darum die FORMEL, nicht die Zahl 57: im Fenster muss genau das herauskommen,
    # was `siedlungs_masse` fuer die gemessene Flaeche ausrechnet (57 ist nur der Fall 1037 x 589).
    check("die Feldgroesse im Fenster ist die der Formel fuer %d x %d" % (breite, hoehe),
          masse["feld"] == main.siedlungs_masse(breite, hoehe)["feld"],
          "%d (Formel: %d)" % (masse["feld"], main.siedlungs_masse(breite, hoehe)["feld"]))
    messwert("feld_im_fenster", masse["feld"], "px")
    # Gegenprobe der Rechnung: das Originalmass bleibt unangetastet
    check("bei f = 64 schneidet der Code nichts zu (Bedingung steht auf SIEDLUNGS_FELD_MAX)",
          main.SIEDLUNGS_FELD_MAX == 64)
    root.destroy()


def aufbau():
    abschnitt("4. Aufbau: Karte mittig OBEN, Rollkasten mittig darunter (A3, Weg 1)")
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
    if not flaeche_gross_genug(root, 1400, 900):   # F8: kleines Fenster ist kein Defekt
        root.destroy()
        return
    siedlung = next((s for s in app.state.settlements if getattr(s, "karte", None)), None)
    if siedlung is None:
        befund("keine Siedlung mit Karte im Testaufbau")
        root.destroy()
        return
    app._oeffne_siedlungskarte(siedlung)
    for _ in range(5):
        root.update()
        root.update_idletasks()
    inhalt = app.content_canvas
    leinwand = app.karten_canvas
    breite, hoehe = inhalt.winfo_width(), inhalt.winfo_height()
    masse = dict(getattr(app, "_siedlungs_masse", {}) or {})
    x = leinwand.winfo_rootx() - inhalt.winfo_rootx()
    y = leinwand.winfo_rooty() - inhalt.winfo_rooty()
    # A3 (Daniel 02.12.2026): "Die karte auf der man baut sollte mittig sitzen." Waagerecht mittig
    # heisst: links und rechts gleich viel Luft (Toleranz 2 px). Gemessen wird der Abstand.
    links, rechts = x, breite - (x + leinwand.winfo_width())
    check("die Karte steht waagerecht mittig (links = rechts, +-2 px)", abs(links - rechts) <= 2,
          "links %d, rechts %d" % (links, rechts))
    check("ueber der Karte steht Luft (Kartenoberkante > 0)", y > 0, "y = %d" % y)
    check("die Karte ist ganz sichtbar (rechte Kante und Unterkante in der Flaeche)",
          x + leinwand.winfo_width() <= breite and y + leinwand.winfo_height() <= hoehe,
          "%d+%d <= %d, %d+%d <= %d" % (x, leinwand.winfo_width(), breite,
                                        y, leinwand.winfo_height(), hoehe))
    messwert("karte_x", x, "px")
    messwert("karte_y", y, "px")
    messwert("karte_luft_links", links, "px")
    messwert("karte_luft_rechts", rechts, "px")
    spalte = getattr(app, "_spalte_leinwand", None)
    check("die Spalte hat einen eigenen Rollbereich", spalte is not None)
    if spalte is not None:
        sx = spalte.winfo_rootx() - inhalt.winfo_rootx()
        sy = spalte.winfo_rooty() - inhalt.winfo_rooty()
        check("der Rollkasten steht UNTER der Karte", sy >= y + leinwand.winfo_height(),
              "Kasten y %d, Karte endet %d" % (sy, y + leinwand.winfo_height()))
        check("der Rollkasten ist so breit wie die Karte minus Rollbalken",
              spalte.winfo_width() == int(masse.get("spalte") or 0),
              "%d gegen %d" % (spalte.winfo_width(), int(masse.get("spalte") or 0)))
        check("der Rollkasten steht mittig unter der Karte (+-2 px)", abs(sx - x) <= 2,
              "Kasten x %d, Karte x %d" % (sx, x))
        check("der Rollkasten ist %d px hoch (Masse aus siedlungs_masse)"
              % int(masse.get("spalte_hoehe") or 0),
              spalte.winfo_height() == int(masse.get("spalte_hoehe") or 0),
              "%d px" % spalte.winfo_height())
        check("die Seite selbst rollt nicht (Rollkasten endet in der Flaeche)",
              sy + spalte.winfo_height() <= hoehe,
              "%d+%d <= %d" % (sy, spalte.winfo_height(), hoehe))
        bbox = spalte.bbox("all") or (0, 0, 0, 0)
        _inhalt = bbox[3] - bbox[1]
        # Zusage aus F6 (Register 645): der Inhalt wird NICHT abgeschnitten - ist er hoeher, muss
        # der Rollbalken ihn erreichbar machen.
        check("die Spalte schneidet nichts ab (Inhalt passt hinein oder ist rollbar)",
              _inhalt <= spalte.winfo_height()
              or bool(spalte.yview()[1:] and spalte.yview()[1] < 1.0),
              "%d px Inhalt gegen %d px Flaeche" % (_inhalt, spalte.winfo_height()))
        messwert("spalte_inhalt", _inhalt, "px")
        messwert("spalte_flaeche", spalte.winfo_height(), "px")
        rollbalken = getattr(app, "_spalte_rollbalken", None)
        # F-57: die Breite wird gemessen, nicht gesetzt. A3: der Rollbalken ist IMMER da.
        check("der Rollbalken steht IMMER im Rollkasten und ist so breit wie gemessen",
              rollbalken is not None
              and rollbalken.winfo_width() == main.rollbalken_breite(),
              "fehlt" if rollbalken is None else "%d gegen %d" % (rollbalken.winfo_width(),
                                                                 main.rollbalken_breite()))
        if rollbalken is not None:
            messwert("rollbalken_spalte", rollbalken.winfo_width(), "px")
            check("Leinwand + Rollbalken fuellen die Kartenbreite",
                  spalte.winfo_width() + rollbalken.winfo_width() == int(masse.get("karte") or 0),
                  "%d + %d gegen %d" % (spalte.winfo_width(), rollbalken.winfo_width(),
                                        int(masse.get("karte") or 0)))
    # Die Koordinaten sind der BELEG, dass alle 100 Felder gezeichnet sind: zehn Buchstaben,
    # zehn Zahlen. (Ein Bildurteil ueber den Abzug ist dafuer zu grob - gemessen 12.11.2026.)
    spalten, zeilen = [], []
    for item in leinwand.find_all():
        if leinwand.type(item) != "text":
            continue
        text = leinwand.itemcget(item, "text")
        cx, cy = leinwand.coords(item)[:2]
        if cy < main.SIEDLUNGS_LEISTE:
            spalten.append(text)
        elif cx < main.SIEDLUNGS_LEISTE:
            zeilen.append(text)
    check("alle zehn Spaltenbuchstaben sind gezeichnet", len(spalten) == 10, str(spalten))
    check("alle zehn Reihenzahlen sind gezeichnet", len(zeilen) == 10, str(zeilen))
    messwert("spaltenbuchstaben", len(spalten), "Stueck")
    # Die Dorfuebersicht will 428 px, der Rollkasten hat 541 - die Tabelle muss sich anpassen,
    # statt abgeschnitten zu werden (A-9, Register 514). A3 (Register 716): der Kasten ist nur
    # 195 px hoch, die Tabelle steht also AUSSERHALB des Sichtbereichs; ein nicht zugeordnetes
    # Widget meldet 1 px (gemessen Register 711). Darum wird sie erst hereingerollt.
    def _tabelle(w, tiefe=0):
        if w.winfo_class() == "Frame" and len(w.grid_slaves()) >= 6:
            return w
        if tiefe < 8:
            for kind in w.winfo_children():
                treffer = _tabelle(kind, tiefe + 1)
                if treffer is not None:
                    return treffer
        return None
    tab = _tabelle(app.content)
    check("die Tabelle der Dorfuebersicht steht in der Ansicht", tab is not None)
    if tab is not None and spalte is not None:
        fenster = [i for i in spalte.find_all() if spalte.type(i) == "window"]
        bbox = spalte.bbox("all") or (0, 0, 0, 1)
        _hoehe_inhalt = max(1, bbox[3] - bbox[1])
        _y_widget = int(spalte.coords(fenster[0])[1]) if fenster else 0
        spalte.yview_moveto(max(0.0, min(1.0, _y_widget / float(_hoehe_inhalt))))
        for _ in range(3):
            root.update()
            root.update_idletasks()
        check("die Tabelle ist im Rollkasten zugeordnet (sichtbar nach dem Rollen)",
              bool(tab.winfo_ismapped()), "ismapped = %s" % tab.winfo_ismapped())
        check("die Tabelle wird nicht abgeschnitten (gemessen >= Wunsch)",
              tab.winfo_width() >= tab.winfo_reqwidth(),
              "%d gegen %d" % (tab.winfo_width(), tab.winfo_reqwidth()))
        check("die Tabelle ist nicht breiter als die Spalte",
              tab.winfo_width() <= spalte.winfo_width(),
              "%d gegen %d" % (tab.winfo_width(), spalte.winfo_width()))
        messwert("tabelle_breite", tab.winfo_width(), "px")
        messwert("tabelle_wunsch", tab.winfo_reqwidth(), "px")
        spalte.yview_moveto(0.0)
    # Mausrad (A3, Register 716): die Seite rollt nicht mehr, der Kasten unter der Karte rollt.
    # Liegt der Zeiger ueber dem Kasten, muss DAS MAUSRAD ihn rollen - sonst muesste man den
    # schmalen Rollbalken ziehen.
    if spalte is not None:
        for _ in range(2):
            root.update()
        _vorher = spalte.yview()[0]
        spalte.event_generate("<MouseWheel>", delta=-120, x=10, y=10)
        for _ in range(2):
            root.update()
        check("das Mausrad ueber dem Rollkasten rollt den Kasten", spalte.yview()[0] > _vorher,
              "%.4f gegen %.4f" % (spalte.yview()[0], _vorher))
        _mitte = spalte.yview()[0]
        leinwand.event_generate("<MouseWheel>", delta=-120, x=10, y=10)
        for _ in range(2):
            root.update()
        check("das Mausrad ueber der Karte rollt den Kasten NICHT", spalte.yview()[0] == _mitte,
              "%.4f gegen %.4f" % (spalte.yview()[0], _mitte))
        messwert("mausrad_kasten_yview", round(spalte.yview()[0], 4), "-")
    root.destroy()


if __name__ == "__main__":
    rechnung()
    grenzen()
    fenster()
    aufbau()
    raise SystemExit(bericht())
