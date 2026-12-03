# Nebelseetal Remake — Pre-Release-Testversion

<img src="assets/bilder/logo_nebelseetal_klein.png" alt="Nebelseetal Remake" width="720">

*Logo: Chris Fred Däubner, für Daniel Kössl entworfen.*

**Ein Einzelspieler-Remake des historischen Browserspiels Nebelseetal.** Läuft lokal, offline,
kostenlos. Windows-Testversion als `.exe`, kein Python nötig.

> **Dies ist eine Vorabversion** (`V_0.0.9`, 03.12.2026). Sie ist zum Ausprobieren und Fehlersammeln
> gedacht, nicht als fertiges Spiel. Was fehlt, steht ehrlich unter [Bekannte Grenzen](#bekannte-grenzen).
> **Die Gestaltung ist noch nicht fertig:** im Dezember werden 18 Bilddateien und sechs neue
> Haus-Wappen nachgeliefert — bis dahin zeichnet das Spiel an diesen Stellen gezeichnete
> Ersatzflächen. Es fehlt Aussehen, keine Funktion.

---

## Was das Spiel ist

Du übernimmst die Rolle eines Herrschers in einer zersprungenen Welt. Sechs Bruchstücke treiben im
magischen Raum Limbus, verbunden nur durch Portale. Du gründest Siedlungen, produzierst Rohstoffe,
stellst Waren her, forschst, rüstest aus, bildest Einheiten aus, kämpfst und reist in andere Welten.

Der Kreislauf: **gründen → produzieren → forschen → ausrüsten → ausbilden → bewegen → kämpfen → punkten.**

- bis zu **6 Siedlungen** je Reich, **10 Siedler** je Siedlung und **5 je Haus**
- **7 Geländearten**, **9 Rohstoffe**, **17 Waren**, **28 Einheiten**, **20 Gebäude**, **21 Forschungen**
- **fünf Nachbarn** mit eigener Wirtschaft: Haug raubt, Brynhild wacht, Grom baut, Silra späht,
  Krank vergisst nichts
- **kein Sieg, sondern Ruhm:** vier Auszeichnungen — Feldherr, Forscher, Händler, Gesamtherrscher
- vollständige Anleitung im Spiel über den Berater

Ausführlicher: [Die offizielle Erklärung](SPIEL_ERKLAERUNG.md) · [Die Chronik der Welt](CHRONIK_DER_WELT.md)
· [Sechs Häuser, sechs Welten](FRAKTIONEN_WELTEN.md) · [Die Geschichte als PDF](CHRONIK_DER_WELT.pdf) · [Erste Eindrücke einer späteren Version](VORSCHAU.md)

## Diese Version herunterladen und starten

1. Im Bereich **Releases** das Paket `Nebelseetal_Pre_Release_V_0.0.9.zip` herunterladen (rund 101 MB,
   direkt: [V_0.0.9](https://github.com/Decay03101991/Nebelseetal-Remake/releases/tag/v_0.0.9)).
2. ZIP-Inhalt in einen **neuen leeren Ordner** entpacken (nicht in einen Windows-geschützten Ordner).
3. `Nebelseetal_Pre_Release_V_0.0.9.exe` per Doppelklick starten. Python ist nicht nötig.
4. Beim ersten Start ein **eigenes Passwort** festlegen und notieren — es bleibt lokal auf dem Rechner.
5. Spielen. Fehler bitte nach `FEHLER_MELDEN.txt` (liegt im ZIP) notieren.

Die Testversion startet **leer**: keine mitgelieferten Spielstände, kein fremdes Passwort, ein eigener
Speicherordner unter `%LOCALAPPDATA%\Nebelseetal_Remake\Demo\`. Voraussetzungen und Grenzen stehen in
`SYSTEMANFORDERUNGEN.txt` und `BEKANNTE_GRENZEN.txt` im ZIP.

**macOS:** es gibt **keine** `.app`. Eine echte Fassung müsste auf einem Mac gebaut *und geprüft*
werden — dieser Rechner ist ein Windows-Rechner, deshalb wird hier nichts angeboten, was niemand
getestet hat.

## Was in diesem Repository liegt

| Ordner / Datei | Inhalt |
|---|---|
| `src/` | der Spielcode, jeder Block und jede Funktion am Zeilenende erklärt |
| `data/` | alle Spieldaten als JSON — Einheiten, Waren, Gebäude, Forschungen, Welten, Texte |
| `assets/` | Bilder: Icons, Karten, Wappen, Burgen, Gebäudehintergründe |
| `release_vorlage/` | die Infodateien, die im Release-ZIP liegen |
| `START_SPIEL_WINDOWS.bat` | das Spiel aus dem Quellcode starten (braucht Python) |
| `SPIEL_ERKLAERUNG.md` | was das Spiel ist, offiziell |
| `BESUCHER.md` | wie dieses Spiel entstanden ist — für Besucher, grob |
| `FRAKTIONEN_WELTEN.md` | die sechs Häuser, ihre Wappen, die sechs Welten |
| `CHRONIK_DER_WELT.md` / `.pdf` | die Geschichte der Welt, als Buch gestaltet |
| `VORSCHAU.md` | erste Eindrücke einer späteren Version: Fraktionen, Gebäude, Burgen, Panoramen |

Die Entwicklungsdokumentation, die Prüfdateien und die Werkzeuge liegen **ebenfalls** im Repository
(`docs/`, `tests/`, `tools/`) — dieses Repository ist Werkstatt und Auslage zugleich. Die Quellen des
Originals dagegen liegen **nicht** darin (siehe [Rechte](#rechte)).

## Herkunft und Transparenz

Das Remake entsteht als **Arbeit von Daniel Kössl mit einem Hermes-Agent-System und dessen
Coding-Subagenten**. Die Agenten haben Code geschrieben, geprüft und dokumentiert; die Entscheidungen
über Inhalt, Ton, Regeln und Gestaltung liegen beim Entwickler.

**Der Agent hat einen Namen: „Weltenfresser“.** Er ist der Hermes-Agent von Daniel Kössl und läuft auf
dessen Rechner. Seine Rolle im Projekt, offen gesagt:

| Rolle | Was der Agent konkret tut |
|---|---|
| **Umsetzer** | schreibt den Spielcode und die Datendateien, Modul für Modul, jede Zeile erklärt |
| **Prüfer** | legt Prüfdateien an, rechnet Zahlen gegen die Originalquellen nach, fährt Prüfläufe über den ganzen Code und meldet, was rot ist — auch wenn es seine eigene Arbeit war |
| **Chronist** | führt Entwicklungsprotokoll, Prüfregister und Übergaben, damit keine Entscheidung verloren geht |
| **Koordinator** | zerlegt große Aufgaben in Schnitte, delegiert an Subagenten, führt deren Ergebnisse zusammen |
| **Autor mit Grenzen** | schreibt Dokumente und Entwürfe — aber die Geschichte der Welt und die Gestaltung des Buches kamen aus einem bewusst stärkeren Modell, auf Anweisung des Entwicklers |
| **Bremse** | hält an, wenn eine Entscheidung dem Entwickler gehört: was Regeln, Geld, Daten oder Spielgefühl betrifft, wird gefragt statt entschieden |

Wo der Agent irrt, steht der Irrtum im Protokoll — falsche Schnitte, fehlerhafte Messungen und
widerlegte Annahmen eingeschlossen. Das ist Absicht: ein Agent, der seine Fehler aufschreibt, ist
prüfbar; einer, der sie weglässt, nicht.

**Sicherheit und Kontrolle stehen an erster Stelle** — im ganzen System und damit auch im
Entwicklungssystem. Die Agenten arbeiten hierarchisch nach Regeln und Skills, und die Rechte sind
geteilt: es gibt Rollen, die nur lesen dürfen, und Rollen, die schreiben dürfen. Was eine Rolle nicht
darf, kann sie auch nicht versehentlich tun. Jede Änderung an einer Regel oder einem Skill wird mit
Grund, Freigabe und Rückrollweg protokolliert.


Welche KI wofür eingesetzt wurde, grob:

| KI | Auftrag (grob) | Ausgaben (grob) |
|---|---|---|
| Hermes-Agent mit `deepseek-v4-flash` | der Hauptteil der Arbeit: Code, Prüfungen, Dokumentation | der überwiegende Teil der Gesamtausgaben |
| Großes DeepSeek-Modell (`deepseek-v4-pro`), einzelne Aufträge | Entwürfe für Regeln, Konzepte und die Chronik der Welt | wenige Cent je Auftrag |
| GPT-6-Astra | einzelne Bilddeutungen und Gutachten | rund ein US-Dollar je Auftrag |
| GPT-Chat-Abo | einzelne Text- und Gestaltungsteile | im Abo enthalten |

**Gesamtausgaben für KI bis zu dieser Vorabversion: rund 52 US-Dollar**, überwiegend für
`deepseek-v4-flash`. Keine Token-Zahlen, keine Prompts, keine Protokolle — nur diese grobe Zuordnung.

**Zum früheren Stand:** Ein früherer Stand dieses Projekts war bereits auf GitHub veröffentlicht. Der
Entwickler hat diesen Stand zurückgenommen und das Projekt neu bewertet. Dieses Repository ist der
daraus hervorgegangene, offizielle Pre-Release-Stand.

## Bekannte Grenzen

- **Vorabversion.** Kein fertiges Spiel, keine Kompatibilitätszusage.
- **Stand dieser Fassung:** 03.12.2026, Prüfstand **241 von 241 grün** (12.731 Prüfungen, 0 Fehler).
- **Die Gestaltung folgt im Dezember:** 18 Bilddateien (Kopfbänder, Kennzeichen, Rahmen,
  Hintergründe, zwei Ladebilder, drei Portraits, drei Wappen, zwei Leisten-Endstücke) und sechs neue
  Haus-Wappen. Sollwerte: `data/bildpaket_dezember.json`, Bestellliste `docs/BILDPAKET_DEZEMBER_2026.md`.
- **Weltensprung:** kostet seit dieser Fassung **500 Mana plus 100 Gold** (der belegte Originalwert
  5.000 bleibt in `data/welten.json` stehen) — Register 664.
- **Die sechs Welten stehen.** `data/welten.json` führt sechs Dimensionen, alle mit einer belegten Welt
  belegt; der Umbau von zwanzig Limbus-Plätzen auf diese sechs ist abgeschlossen.
- **Alle acht Kampfregeln des Handbuchs sind gebaut** (Stand 03.12.2026): Fußtruppen-Begriff,
  Fluchtformel, Beute-Verteilung, Beute-Reihenfolge (Gold zuerst), Turmschaden, Mauerreparatur
  mit Bauzeit, Vorrunden-Wiederholung und Gerätebeute.
- **Diplomatie ist gebaut:** Gunst, Status, drei Vertragstypen (Nichtangriffspakt, **Handelsabkommen**, Durchmarschrecht), Rachetopf und die drei Ereignisse. Das Handelsabkommen nutzt den vorhandenen Handelsweg (`spieloekonomie.handel_start`), es gibt keinen zweiten.
- **Handelspunkte** werden je abgeschlossenem Handelsvertrag gebucht.
- **Kein Ton, keine Musik.** Die Oberfläche ist eine Windows-Oberfläche mit Ingame-Fenstern.
- **Nur auf Windows getestet** (Windows 11, 64 Bit). Windows 10, ARM und kleine Displays sind ungeprüft.
- **Admin-Werkzeuge sind in dieser Fassung gesperrt.** Sie gehören zur Entwicklerfassung, nicht zur
  Testversion.
- SmartScreen kann bei unbekanntem Herausgeber warnen. Die Prüfsumme steht in `SHA256SUMS.txt` im ZIP.

## Rechte

Der Quelltext ist einsehbar. Eine Nutzungslizenz ist für diese Vorabversion **noch nicht festgelegt** —
wer den Code verwenden will, fragt bitte vorher.

**Die Quellen des Originals liegen nicht in diesem Repository.** Handbuch, Handbuchbilder,
Website-Grafiken und Zeitschriftenmaterial des historischen Spiels werden nur lokal zum Nachprüfen
aufbewahrt; sie sind am 11.11.2026 aus dem öffentlichen Stand genommen worden. Die im Spiel verwendeten
Bilder stammen aus eigenen Lieferungen und eigenen Generierungen.

**Offen und ehrlich gesagt:** die Geländekacheln des Spielfelds (`assets/karten/spielfeld/`, 127 Bilder)
sind aus historischen Kartenvorlagen abgeleitet. Ob und in welchem Umfang das zulässig ist, ist **nicht
abschließend geklärt**; die Vorlagen selbst liegen nicht mehr im Repository.

**Logo:** das Banner mit dem Schriftzug NEBELSEETAL hat **Chris Fred Däubner** für Daniel Kössl
entworfen. Es ist ein fertiges Werk und steht unter seinem Urheberrecht — es wird hier mit seiner
Zustimmung gezeigt und darf nicht ohne seine Erlaubnis weiterverwendet werden. Die Datei liegt als
`assets/referenzbilder/Logo_Nebelseetal_20261106.png` (Original, 3500 × 3500, freigestellt) und als
web-optimierte Fassung `assets/bilder/logo_nebelseetal_klein.png` bzw. `.webp`.

**Bildwelt:** die gemalten Panoramen, Gebäudekacheln und Banner des Nebelseetals stammen von
**Chris Fred Däubner**. Er hat sie mit KI eigens für dieses Spiel erzeugt, danach selbst bearbeitet
und an Daniel Kössl geliefert; sie stehen unter seinem Urheberrecht und dürfen nicht ohne seine
Erlaubnis weiterverwendet werden. Ablage, Zuordnung und Messungen stehen in
`docs/design/DESIGN_LIEFERUNG_CHRIS_20261109.md`.

**Chris im Netz:** Chris Fred Däubner zeigt seine Arbeiten auf Instagram unter
[three_ghosts.mp4](https://www.instagram.com/three_ghosts.mp4). Der Link steht hier **auf seinen Wunsch** und ist die einzige
Stelle im Projekt, die auf seine Seite führt.

## Fehler melden

Bitte mit Beschreibung, was du getan hast, was du erwartet hast und was passiert ist — ohne Passwörter
und ohne private Spielstände. Das Formular liegt als `FEHLER_MELDEN.txt` im Release-ZIP.
