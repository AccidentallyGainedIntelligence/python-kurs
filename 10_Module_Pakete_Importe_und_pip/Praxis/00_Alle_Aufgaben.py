"""Kapitel 10 – Sammel-Startdatei ``00_Alle_Aufgaben.py`` (Module, Pakete, Importe und pip).

Fuehrt alle sieben Praxisaufgaben dieses Kapitels gebuendelt aus und importiert
dabei direkt das eigene Modul ``mathetools.py`` sowie die einzelnen
Aufgabenmodule dieses Ordners.

Hinweis zu Aufgabe 7 (tkinter):
Beim automatischen Sammellauf wird die Quiz-Logik (Mischen + Pruefen) ohne
blockierendes GUI-Fenster ausgefuehrt. Fuer das grafische Fenster direkt
``07_Tkinter_Module_Quiz.py`` starten.

>>> ergebnis = starte_alle_aufgaben(mit_ausgabe=False)
>>> ergebnis["aufgabe_1_satz"].endswith(".")
True
>>> ergebnis["aufgabe_2_dateianzahl"] >= 5
True
>>> len(ergebnis["aufgabe_4_passwort"])
14
>>> round(ergebnis["aufgabe_5_stoppuhr_sekunden"], 2)
4.25
>>> round(ergebnis["aufgabe_6_mathetools"]["kreis_flaeche"], 2)
78.54
>>> ergebnis["aufgabe_7_quiz_korrekt"]
True
"""

import importlib.util
import os
import sys

_ORDNER = os.path.dirname(os.path.abspath(__file__))
if _ORDNER not in sys.path:
    sys.path.insert(0, _ORDNER)

import mathetools


def _lade_modul(dateiname: str, modulname: str):
    """Laedt eine nummerierte Aufgaben-Datei sauber per Dateipfad."""
    pfad = os.path.join(_ORDNER, dateiname)
    spec = importlib.util.spec_from_file_location(modulname, pfad)
    modul = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(modul)
    return modul


def starte_alle_aufgaben(mit_ausgabe: bool = True) -> dict[str, object]:
    """Fuehrt alle sieben Praxisaufgaben aus und liefert ein Pruef-Dict."""
    m1 = _lade_modul("01_Zufallssatz_Generator.py", "a1_satz")
    m2 = _lade_modul("02_Verzeichnis_Scanner.py", "a2_scan")
    m3 = _lade_modul("03_Pip_Pakete_Versionstest.py", "a3_pip")
    m4 = _lade_modul("04_Passwort_Generator.py", "a4_pw")
    m5 = _lade_modul("05_Stoppuhr_Time.py", "a5_uhr")
    m7 = _lade_modul("07_Tkinter_Module_Quiz.py", "a7_quiz")

    satz = m1.erstelle_zufallssatz(seed=7)
    dateien = m2.scanne_verzeichnis(_ORDNER)
    pakete = m3.pruefe_datenpakete()
    passwort = m4.generiere_passwort(laenge=14, komplex=True, seed=99)

    uhr = m5.Stoppuhr()
    uhr.start(jetzt=200.0)
    dauer = uhr.stopp(jetzt=204.25)

    geometrie = {
        "kreis_flaeche": mathetools.kreis_flaeche(5),
        "kreis_umfang": mathetools.kreis_umfang(5),
        "rechteck_flaeche": mathetools.rechteck_flaeche(6, 8),
        "rechteck_umfang": mathetools.rechteck_umfang(6, 8),
        "dreieck_flaeche": mathetools.dreieck_flaeche(5, 12, 13),
        "dreieck_umfang": mathetools.dreieck_umfang(5, 12, 13),
    }

    gemischt = m7.mische_optionen(m7.QUIZ_FRAGE["optionen"], seed=42)
    quiz_ok = m7.pruefe_antwort(m7.QUIZ_FRAGE["richtig"], m7.QUIZ_FRAGE["richtig"])

    if mit_ausgabe:
        print("=== Aufgabe 1: Zufallssatz ===")
        print(" ", satz)
        print("\n=== Aufgabe 2: Verzeichnis-Scanner ===")
        print(f"  {len(dateien)} Dateien im Ordner Praxis gefunden.")
        print("\n=== Aufgabe 3: pip-Pakete (numpy, matplotlib, pandas) ===")
        for name, status in pakete.items():
            print(f"  {name}: {status}")
        print("\n=== Aufgabe 4: Sicheres Passwort (14 Zeichen, komplex) ===")
        print(" ", passwort)
        print("\n=== Aufgabe 5: Stoppuhr (time.time) ===")
        print("  Beispielmessung:", m5.formatiere_dauer(dauer))
        print("\n=== Aufgabe 6: Eigenes Modul mathetools.py ===")
        print(
            f"  Kreis A={geometrie['kreis_flaeche']:.2f}, "
            f"Rechteck U={geometrie['rechteck_umfang']:.2f}, "
            f"Dreieck A={geometrie['dreieck_flaeche']:.2f}"
        )
        print("\n=== Aufgabe 7: Tkinter-Quiz (Logik-Pruefung) ===")
        print(f"  Gemischte Optionen: {len(gemischt)}, Auswertung korrekt: {quiz_ok}")
        print("  Fuer das GUI-Fenster direkt '07_Tkinter_Module_Quiz.py' ausfuehren.")

    return {
        "aufgabe_1_satz": satz,
        "aufgabe_2_dateianzahl": len(dateien),
        "aufgabe_3_pakete": pakete,
        "aufgabe_4_passwort": passwort,
        "aufgabe_5_stoppuhr_sekunden": dauer,
        "aufgabe_6_mathetools": geometrie,
        "aufgabe_7_quiz_korrekt": quiz_ok,
    }


if __name__ == "__main__":
    starte_alle_aufgaben(mit_ausgabe=True)
