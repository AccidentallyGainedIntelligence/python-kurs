"""Kapitel 11 · Sammel-Startdatei (A) – Alle Praxisaufgaben zu Klassen und Objekten ausführen.

>>> ergebnis = starte_alle_aufgaben(mit_ausgabe=False)
>>> ergebnis["aufgaben_1_4_flotte_km"]
24600.0
>>> ergebnis["aufgaben_1_4_fahrtenbuch"]
['100 km gefahren']
>>> ergebnis["aufgabe_5_buch"]
'Der Marsianer – 145/520 Seiten gelesen'
>>> ergebnis["aufgabe_6_timer"]
'Dauer: 3.75 Sekunden'
>>> ergebnis["aufgabe_7_warenkorb_gesamt"]
5.95
>>> ergebnis["zusatz_geld_summe"]
'25.00 EUR'
>>> ergebnis["zusatz_punkte_stand"]
'Punkte: 1100'
"""

import importlib.util
import os

_ORDNER = os.path.dirname(os.path.abspath(__file__))


def _lade_modul(dateiname: str, modulname: str):
    """Lädt eine nummerierte Aufgaben-Datei sauber über ``importlib.util``."""
    pfad = os.path.join(_ORDNER, dateiname)
    spec = importlib.util.spec_from_file_location(modulname, pfad)
    assert spec is not None and spec.loader is not None
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def starte_alle_aufgaben(mit_ausgabe: bool = True) -> dict[str, object]:
    """Führt alle Praxisaufgaben dieses Kapitels aus und liefert ein Prüf-Dictionary."""
    # Alle fünf A-Aufgabenmodule dynamisch aus diesem Ordner laden
    m1 = _lade_modul("01_A_Auto_Flotte_Tank_Fahrtenbuch.py", "k11_a1_4")
    m2 = _lade_modul("02_A_Buch_Lesefortschritt.py", "k11_a5")
    m3 = _lade_modul("03_A_Timer_Klasse.py", "k11_a6")
    m4 = _lade_modul("04_A_Produkt_und_Warenkorb.py", "k11_a7")
    m5 = _lade_modul("05_A_Zusatz_Geld_und_Punkte.py", "k11_zusatz")

    # Aufgaben 1–4: Auto, Vergleich (>), Tank, Fahrtenbuch & Flotte
    if mit_ausgabe:
        print("=== Aufgaben 1–4: Auto & Flotte ===")
    vw = m1.Auto("VW", "Silber", kilometerstand=15000, tankinhalt=0.0, verbrauch_pro_100km=6.5)
    skoda = m1.Auto("Skoda", "Blau", kilometerstand=9500, tankinhalt=12.0, verbrauch_pro_100km=5.0)
    vw.fahren(100, mit_ausgabe=mit_ausgabe)
    vw.tanken(25.0)
    vw.fahren(100, mit_ausgabe=mit_ausgabe)
    flotte = m1.Flotte()
    flotte.hinzufuegen(vw)
    flotte.hinzufuegen(skoda)
    if mit_ausgabe:
        print(flotte.anzeigen())
        vw.zeige_fahrtenbuch(mit_ausgabe=True)
        print("VW > Skoda:", vw > skoda)

    # Aufgabe 5–7: Buch, Timer & Warenkorb
    buch = m2.Buch("Der Marsianer", "Andy Weir", 520)
    buch.lesen(145)
    if mit_ausgabe:
        print("\n=== Aufgabe 5: Buch ===")
        print(buch)

    timer = m3.Timer()
    timer.start(zeitstempel=200.0)
    timer.stop(zeitstempel=203.75)
    if mit_ausgabe:
        print("\n=== Aufgabe 6: Timer ===")
        print(timer)

    korb = m4.Warenkorb()
    korb = korb + m4.Produkt("Kaffee", 4.80) + m4.Produkt("Hafermilch", 1.95) + m4.Produkt("Banane", 1.15)
    korb.entfernen("Hafermilch")
    if mit_ausgabe:
        print("\n=== Aufgabe 7: Produkt & Warenkorb ===")
        print(korb.anzeigen())

    # Zusatzaufgaben 1 & 2: Geld & Punkte
    geld_summe = m5.Geld(18.40, "EUR") + m5.Geld(6.60, "EUR")
    punkte = m5.Punkte(850)
    punkte += m5.Punkte(250)
    if mit_ausgabe:
        print("\n=== Zusatzaufgaben: Geld & Punkte ===")
        print("Geld-Summe:", geld_summe)
        print("Punktestand:", punkte)

    return {
        "aufgaben_1_4_flotte_km": flotte.gesamtkilometer(),
        "aufgaben_1_4_fahrtenbuch": vw.zeige_fahrtenbuch(mit_ausgabe=False),
        "aufgabe_5_buch": str(buch),
        "aufgabe_6_timer": str(timer),
        "aufgabe_7_warenkorb_gesamt": korb.gesamtpreis(),
        "zusatz_geld_summe": str(geld_summe),
        "zusatz_punkte_stand": str(punkte),
    }


if __name__ == "__main__":
    starte_alle_aufgaben(mit_ausgabe=True)
