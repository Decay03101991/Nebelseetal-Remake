# -*- coding: ascii -*-
"""A3: das Spielfeld ist fest, die Seite rollt nicht (gemessen 01.12.2026, Register 703).

HINTERGRUND. Die anonyme Rueckmeldung vom 01.12.2026 sagte: "Da eventuell das Spielfeld mittig fest
platzieren, damit es immer fester Bestandteil des Gesamten ist. Und die uebrigen Sachen koennen
gescrollt werden." Der Einbau von Register 692 landete in `_render_maps` - einer Ansicht, die seit
01.11.2026 (Schnitt S-2, Daniel M-10) stillgelegt und nie verdrahtet war. Daniels Wort am 02.12.2026:
"dann weg damit bitte wenn es alter code ist" - die Ansicht samt der A3-Helfer ist GELOESCHT
(Register 704). Diese Wache haelt beide Seiten fest: die Loeschung und die Zusage der lebenden Ansicht.

Die Messung am 01.12.2026 zeigt: die Zusage traegt bereits die LEBENDE Ansicht
`_render_settlement_map` - die Seite rollt nicht (Rollbereich = sichtbare Hoehe), die Textspalte hat
ihren eigenen Rollbalken, das Spielfeld steht als eigene Leinwand daneben. Was fehlt, ist nur
"mittig" - und rechts neben der Spalte ist mit F-47 entschieden.

Was diese Datei zusichert:
  1. VERDRAHTUNG: `Siedlungskarte` zeigt auf `_render_settlement_map`; die alte Ansicht
     `_render_maps` und ihre A3-Helfer sind GELOESCHT (02.12.2026). `MAPS` bleibt - es wird vom
     lebenden Code gebraucht.
  2. SEITE: der Inhalt passt in das Fenster - kein Rollen der ganzen Seite, also kann das Spielfeld
     nicht wegscrollen.
  3. SPALTE: die Textspalte rollt INNEN (eigener Rollbalken) - "die uebrigen Sachen" sind scrollbar.
  4. SPIELFELD: die Kartenleinwand ist so gross wie gemessen und liegt vollstaendig im Fenster.
  5. GEGENPROBE: rollt die Spalte, bleibt die Karte an ihrer Bildschirmposition (Versatz 0).

Aufruf: python -X utf8 tests/test_a3_festes_spielfeld.py
"""
from __future__ import annotations

# --- Pruefstand-Kopf (M1, 12.11.2026): Art, Stufe, BETRIFFT, DATEN ----------------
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

NICHT_PRUEFBAR = []


def quelle() -> str:
    return open(os.path.join(SRC, "main.py"), encoding="utf-8").read()


def finde_karte(app, kante_px):
    """Die Kartenleinwand im Baum: die Leinwand, die genau so gross ist wie gemessen."""
    treffer = []

    def lauf(widget):
        for kind in widget.winfo_children():
            if kind.__class__.__name__ == "Canvas":
                try:
                    if (kind.winfo_width() == kante_px and kind.winfo_height() == kante_px):
                        treffer.append(kind)
                except Exception:  # noqa: BLE001
                    pass
            lauf(kind)

    lauf(app.content)
    return treffer[0] if treffer else None


def verdrahtung():
    """1. Die lebende Ansicht ist verdrahtet, der A3-Code von 692 ist toter Beleg."""
    abschnitt("1. Verdrahtung: die Siedlungskarte ist die lebende Ansicht")
    text = quelle()
    check("die Ansichtstabelle fuehrt 'Siedlungskarte' auf _render_settlement_map",
          '"Siedlungskarte": self._render_settlement_map' in text)
    check("die alte Weltkarte ist NICHT verdrahtet ('Karten' fehlt in der Tabelle)",
          '"Karten": self._render_maps' not in text and '"Weltkarte": self._render_maps' not in text)
    check("die alte Ansicht ist GELOESCHT (kein _render_maps mehr)", not hasattr(
        main.NebelseetalApp, "_render_maps"))
    check("auch die A3-Helfer von 692 sind geloescht",
          not hasattr(main.NebelseetalApp, "_welt_zeichnen_aufbau")
          and not hasattr(main.NebelseetalApp, "_welt_startansicht")
          and "self._welt_zeichnen_aufbau(" not in text)
    check("MAPS bleibt stehen - der lebende Code braucht die Kartenmasse",
          isinstance(getattr(main, "MAPS", None), list) and len(main.MAPS) >= 5,
          str(len(getattr(main, "MAPS", []) or [])))


def fenster():
    """2 bis 5. Im echten Fenster: Seite fest, Spalte rollt, Karte steht still."""
    abschnitt("2. Im Fenster: Seite fest, Spalte rollt innen, Karte bleibt stehen")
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
    if not flaeche_gross_genug(root, 1400, 900):
        NICHT_PRUEFBAR.append(1)
        root.destroy()
        befund("Fenster zu klein - A3 nicht messbar (F8) statt rot")
        return
    siedlung = next((s for s in app.state.settlements if getattr(s, "karte", None)), None)
    if siedlung is None:
        befund("keine Siedlung mit Karte im Testaufbau")
        root.destroy()
        return
    app._oeffne_siedlungskarte(siedlung)
    for _ in range(6):
        root.update()
        root.update_idletasks()

    # --- 2. Die Seite rollt nicht
    seite = app.content_canvas
    sichtbar = seite.winfo_height()
    region = str(seite.cget("scrollregion") or "").split()
    gesamt = float(region[3]) if len(region) >= 4 else 0.0
    check("der Seiteninhalt passt in das Fenster (Rollbereich <= sichtbare Hoehe + 2 px)",
          gesamt <= sichtbar + 2, "%.0f gegen %d" % (gesamt, sichtbar))
    messwert("seite_sichtbar", sichtbar, "px")
    messwert("seite_gesamt", gesamt, "px")

    # --- 3. Die Textspalte rollt innen
    spalte = getattr(app, "_spalte_leinwand", None)
    check("die Textspalte ist eine eigene Leinwand", spalte is not None)
    check("die Textspalte hat ihren eigenen Rollbalken", getattr(app, "_spalte_rollbalken", None) is not None)
    if spalte is not None:
        check("die Spalte hat ueberhaupt etwas zu rollen (Rollbereich > 0)",
              bool(str(spalte.cget("scrollregion") or "").strip()),
              str(spalte.cget("scrollregion")))

    # --- 4. Das Spielfeld liegt vollstaendig im Fenster
    masse = dict(getattr(app, "_siedlungs_masse", {}) or {})
    kante = int(masse.get("karte") or 0)
    messwert("spielfeld_kante", kante, "px")
    karte = finde_karte(app, kante) if kante else None
    check("die Kartenleinwand ist gefunden und %d px breit und hoch" % kante, karte is not None)
    if karte is None:
        root.destroy()
        return
    x, y = karte.winfo_rootx(), karte.winfo_rooty()
    rechts, unten = x + karte.winfo_width(), y + karte.winfo_height()
    fenster_links, fenster_oben = root.winfo_rootx(), root.winfo_rooty()
    fenster_rechts = fenster_links + root.winfo_width()
    fenster_unten = fenster_oben + root.winfo_height()
    check("das Spielfeld liegt vollstaendig im Fenster",
          x >= fenster_links and y >= fenster_oben and rechts <= fenster_rechts and unten <= fenster_unten,
          "%d..%d / %d..%d im Fenster %d..%d / %d..%d" % (x, rechts, y, unten,
                                                          fenster_links, fenster_rechts,
                                                          fenster_oben, fenster_unten))

    # --- 5. Gegenprobe: rollt die SPALTE, bewegt sich die Karte NICHT
    vorher = (karte.winfo_rootx(), karte.winfo_rooty())
    spalte.yview_moveto(0.4)
    for _ in range(3):
        root.update()
        root.update_idletasks()
    nachher = (karte.winfo_rootx(), karte.winfo_rooty())
    check("die Karte bleibt beim Rollen der Spalte stehen (Versatz 0,0)",
          vorher == nachher, "%s gegen %s" % (vorher, nachher))
    check("die Spalte hat sich dabei wirklich bewegt (Gegenprobe zur Gegenprobe)",
          abs(spalte.yview()[0] - 0.0) > 0.01, str(spalte.yview()))
    root.destroy()


if __name__ == "__main__":
    verdrahtung()
    fenster()
    bericht()
