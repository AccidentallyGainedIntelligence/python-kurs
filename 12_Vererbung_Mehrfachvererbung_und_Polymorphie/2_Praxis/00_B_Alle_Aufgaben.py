"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 12 · PRAXIS-SAMMELSTARTDATEI
  Alle Praxisaufgaben zu Vererbung und Polymorphie gebündelt starten & prüfen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Alle fünf Fachmodule (Formen, Charakter/Gegenstände, Bankkunden,
     Kreaturen-Kampf und Kartenspiel) dynamisch über importlib.util laden.
  2. Sämtliche Aufgaben in einem zentralen Durchlauf testen und ihre
     Hauptergebnisse strukturiert in einem Prüf-Wörterbuch sammeln.
  3. Verstehen, wie Plugin-Lader und Test-Runner in realen Projekten Module
     anhand ihres Dateipfads einbinden.

Wie eine zentrale Leitstelle lädt diese Datei alle fünf B-Module dieses Ordners
und prüft jede Teilaufgabe mit einem einzigen Aufruf:

  ┌───────────────────────┐      ┌────────────────────────────────────┐
  │ 00_B_Alle_Aufgaben.py │ ──┬─>│ 01_B_Formen_Polymorphie.py         │
  │ (Zentraler Start)     │   ├─>│ 02_B_Charakter_und_Gegenstaende.py │
  └───────────────────────┘   └─>│ ... bis 05_B_Zusatz_Kartenspiel.py │
                                 └────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  importlib.util │ Werkzeug der Python-Standardbibliothek zum Laden von
                 │ Dateien über ihren Pfad (nötig bei Ziffern am Dateianfang).

  seed           │ Fester Startwert für Zufallszahlen (z. B. Kontonummer oder
                 │ Kartenmischen), damit Doctests reproduzierbar bleiben.

  mit_ausgabe    │ Boolescher Schalter: Beim Direktstart sehen wir alle Prints,
                 │ im Doctest laufen die Prüfungen leise im Hintergrund.

Automatische Beispieltests (Doctests):
>>> ergebnis = starte_alle_aufgaben(mit_ausgabe=False)
>>> ergebnis["aufgabe_1_formen"]
['◯ Kreis', '△ Dreieck', '▭ Rechteck']
>>> ergebnis["aufgabe_2_endleben"]
85
>>> ergebnis["aufgabe_3_privatkunde_stand"]
850.0
>>> ergebnis["aufgabe_4_sieger"]
'Pyra'
>>> ergebnis["zusatz_gewinner"] in ("Nora", "Timo", "Unentschieden")
True
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · IMPORT-WERKZEUGE UND AKTUELLEN ORDNER ERMITTELN
# ──────────────────────────────────────────────────────────────────────────────

import importlib.util
import os

_ORDNER = os.path.dirname(os.path.abspath(__file__))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · NUMMERIERTE MODULE ÜBER IHREN DATEIPFAD LADEN
# ──────────────────────────────────────────────────────────────────────────────

def _lade_modul(dateiname: str, modulname: str):
    """Lädt eine nummerierte Aufgaben-Datei sauber über ihren Dateipfad."""
    pfad = os.path.join(_ORDNER, dateiname)
    spec = importlib.util.spec_from_file_location(modulname, pfad)
    assert spec is not None and spec.loader is not None
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ALLE FÜNF AUFGABENMODULE GEMEINSAM AUSFÜHREN UND AUSWERTEN
# ──────────────────────────────────────────────────────────────────────────────

def starte_alle_aufgaben(mit_ausgabe: bool = True) -> dict[str, object]:
    """Führt alle Praxisaufgaben dieses Kapitels aus und liefert ein Prüf-Dict."""
    m1 = _lade_modul("01_B_Formen_Polymorphie.py", "k12_a1")
    m2 = _lade_modul("02_B_Charakter_und_Gegenstaende.py", "k12_a2")
    m3 = _lade_modul("03_B_Bankkunde_Vererbung.py", "k12_a3")
    m4 = _lade_modul("04_B_Kreaturen_Kampf.py", "k12_a4")
    m5 = _lade_modul("05_B_Zusatz_Kartenspiel.py", "k12_a5")

    if mit_ausgabe:
        print("=== Aufgabe 1: Formen (Polymorphie) ===")
    formen = m1.zeichne_alle([m1.Kreis(), m1.Dreieck(), m1.Rechteck()], mit_ausgabe=mit_ausgabe)

    held = m2.Charakter("Kael")
    gift_text = m2.Gift("Nachtschatten", 35).verwenden(held)
    trank_text = m2.Trank("Kraeutertrank", 20).verwenden(held)
    if mit_ausgabe:
        print("\n=== Aufgabe 2: Charakter, Gift und Trank ===")
        print(" ", gift_text)
        print(" ", trank_text)
        print(" ", held.status())

    pk = m3.Privatkunde(
        "Herr",
        "Lukas",
        "Keller",
        "1992-08-19",
        "Lindenweg 14",
        "040-55120",
        kontostand=750.0,
        seed=31,
    )
    pk.einzahlen(220.0)
    pk.auszahlen(120.0)
    gk = m3.Geschaeftskunde(
        "SuedTech",
        "UG",
        "Frau Richter",
        "DE987654321",
        "Industriestr. 22",
        "040-88300",
        kontostand=3500.0,
        seed=19,
    )
    if mit_ausgabe:
        print("\n=== Aufgabe 3: Bankkunden ===")
        print(" ", pk)
        print(" ", gk)

    if mit_ausgabe:
        print("\n=== Aufgabe 4: Kreaturen-Kampf ===")
    sieger = m4.simuliere_kampf(m4.Drache("Pyra"), m4.Goblin("Grok"), mit_ausgabe=mit_ausgabe)

    if mit_ausgabe:
        print("\n=== Zusatz: Kartenspiel 'Hoechste Karte gewinnt' ===")
    spiel = m5.spiele_hoechste_karte("Nora", "Timo", seed=77, mit_ausgabe=mit_ausgabe)

    return {
        "aufgabe_1_formen": formen,
        "aufgabe_2_endleben": held.leben,
        "aufgabe_3_privatkunde_stand": pk.kontostand_einsehen(),
        "aufgabe_4_sieger": sieger.name,
        "zusatz_gewinner": spiel["gewinner"],
    }


# ──────────────────────────────────────────────────────────────────────────────
#  4 · DIREKTSTART IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    starte_alle_aufgaben(mit_ausgabe=True)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zentraler Einstiegspunkt für Fachmodule:
#     Eine Sammel-Startdatei hält die Einzelmodule klein und testet dennoch alle
#     Kapitelaufgaben gemeinsam über deterministische Doctests.
#
#  2. Dynamisches Laden über Dateipfade:
#     importlib.util.spec_from_file_location() lädt nummerierte Python-Dateien
#     zuverlässig, ohne dass das normale import-Schlüsselwort daran scheitert.
#
# ══════════════════════════════════════════════════════════════════════════════
