"""Kapitel 12 – Sammel-Startdatei ``00_Alle_Aufgaben.py`` (Vererbung & Polymorphie).

Fuehrt alle vier Hauptaufgaben und das Zusatz-Kartenspiel gebuendelt aus und
prueft die Kernfunktionen per Doctest.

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

# =============================================================================
# ZWECK DIESER DATEI: ZENTRALER STARTPUNKT (TEST-RUNNER / SAMMELSKRIPT)
# -----------------------------------------------------------------------------
# Praxisbezug:
# In größeren Projekten bündelt man alle Einzelmodule über einen zentralen
# Einstiegspunkt. So lässt sich mit einem einzigen Befehl prüfen, ob alle
# Teilaufgaben (hier Aufgabe 1 bis 4 + Zusatzaufgabe) fehlerfrei laufen.
#
# Warum importlib.util statt normalem `import 01_Formen_Polymorphie`?
# Python-Bezeichner (und damit reguläre Modulnamen) dürfen nicht mit einer Ziffer
# beginnen. Über importlib.util kann man nummerierte Dateien trotzdem sauber über
# ihren Dateipfad laden — genau so arbeiten auch Plugin-Lader in echter Software.
# =============================================================================

import importlib.util
import os

# Ermittelt den absoluten Pfad des Ordners, in dem diese Datei liegt:
_ORDNER = os.path.dirname(os.path.abspath(__file__))


def _lade_modul(dateiname: str, modulname: str):
    """Laedt eine nummerierte Aufgaben-Datei sauber ueber ihren Dateipfad."""
    pfad = os.path.join(_ORDNER, dateiname)
    spec = importlib.util.spec_from_file_location(modulname, pfad)
    assert spec is not None and spec.loader is not None
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def starte_alle_aufgaben(mit_ausgabe: bool = True) -> dict[str, object]:
    """Fuehrt alle Praxisaufgaben dieses Kapitels aus und liefert ein Pruef-Dict."""
    m1 = _lade_modul("01_Formen_Polymorphie.py", "k12_a1")
    m2 = _lade_modul("02_Charakter_und_Gegenstaende.py", "k12_a2")
    m3 = _lade_modul("03_Bankkunde_Vererbung.py", "k12_a3")
    m4 = _lade_modul("04_Kreaturen_Kampf.py", "k12_a4")
    m5 = _lade_modul("05_Zusatz_Kartenspiel.py", "k12_a5")

    # --- Aufgabe 1: Formen und Polymorphie ---
    if mit_ausgabe:
        print("=== Aufgabe 1: Formen (Polymorphie) ===")
    formen = m1.zeichne_alle([m1.Kreis(), m1.Dreieck(), m1.Rechteck()], mit_ausgabe=mit_ausgabe)

    # --- Aufgabe 2: Charakter, Gift und Trank ---
    held = m2.Charakter("Kael")
    gift_text = m2.Gift("Nachtschatten", 35).verwenden(held)
    trank_text = m2.Trank("Kraeutertrank", 20).verwenden(held)
    if mit_ausgabe:
        print("\n=== Aufgabe 2: Charakter, Gift und Trank ===")
        print(" ", gift_text)
        print(" ", trank_text)
        print(" ", held.status())

    # --- Aufgabe 3: Bankkunde, Privatkunde und Geschäftskunde ---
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

    # --- Aufgabe 4: Kreaturen-Kampf ---
    if mit_ausgabe:
        print("\n=== Aufgabe 4: Kreaturen-Kampf ===")
    sieger = m4.simuliere_kampf(m4.Drache("Pyra"), m4.Goblin("Grok"), mit_ausgabe=mit_ausgabe)

    # --- Zusatzaufgabe: Kartenspiel „Höchste Karte gewinnt“ ---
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


# Einstiegspunkt bei direktem Start im Terminal (`python3 00_Alle_Aufgaben.py`):
if __name__ == "__main__":
    starte_alle_aufgaben(mit_ausgabe=True)
