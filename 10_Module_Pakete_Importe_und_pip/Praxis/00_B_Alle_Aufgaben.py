"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 10 · PRAXIS-SAMMELDATEI
  Alle sieben Praxisaufgaben zu Modulen, Paketen und `pip` in einem Lauf
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Das eigene lokale Modul `mathetools.py` direkt per `import mathetools`
     einbinden und nutzen.
  2. Alle sieben Aufgabenmodule dieses Ordners über `importlib.util` dynamisch
     laden und in einem einzigen Durchlauf prüfen.
  3. Verstehen, wie GUI-Logik (Aufgabe 7, `tkinter`) ohne blockierendes Fenster
     automatisch getestet werden kann.

So greift diese Sammeldatei gleichzeitig auf lokale Module und nummerierte
Aufgabendateien zu:

  00_B_Alle_Aufgaben.py
    ├── import mathetools                 (direkter Modul-Import)
    └── _lade_modul("01_B_...py", ...)    (dynamischer Import nummerierter Dateien)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  sys.path   │ Liste aller Ordner, in denen Python nach Modulen sucht – wir
             │ ergänzen `_ORDNER`, damit `import mathetools` von überall klappt.

  mathetools │ Unser selbst geschriebenes Geometrie-Modul `mathetools.py` im
             │ selben Ordner (Kreis, Rechteck, Dreieck).

  importlib  │ Standardmodul zum gezielten Laden einer `.py`-Datei über ihren
             │ Dateipfad (`spec_from_file_location`).

Automatische Beispieltests (Doctests):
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


# ──────────────────────────────────────────────────────────────────────────────
#  1 · SUCHPFAD ABSICHERN UND EIGENES MODUL `mathetools` IMPORTIEREN
# ──────────────────────────────────────────────────────────────────────────────
#  Damit `import mathetools` auch dann funktioniert, wenn diese Datei über
#  `python3 -m doctest` aus einem anderen Verzeichnis aufgerufen wird, fügen wir
#  den aktuellen Ordner einmalig vorn an `sys.path` an.

_ORDNER = os.path.dirname(os.path.abspath(__file__))
if _ORDNER not in sys.path:
    sys.path.insert(0, _ORDNER)

import mathetools


# ──────────────────────────────────────────────────────────────────────────────
#  2 · HILFSFUNKTION ZUM DYNAMISCHEN LADEN DER EINZELAUFGABEN
# ──────────────────────────────────────────────────────────────────────────────

def _lade_modul(dateiname: str, modulname: str):
    """Laedt eine nummerierte Aufgaben-Datei sauber per Dateipfad."""
    pfad = os.path.join(_ORDNER, dateiname)
    spec = importlib.util.spec_from_file_location(modulname, pfad)
    modul = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(modul)
    return modul


# ──────────────────────────────────────────────────────────────────────────────
#  3 · KOMPLETT-DURCHLAUF ALLER SIEBEN PRAXISAUFGABEN
# ──────────────────────────────────────────────────────────────────────────────
#  Hinweis zu Aufgabe 7 (`tkinter`): Im automatischen Sammellauf prüfen wir die
#  reine Quiz-Logik (Mischen + Auswerten), ohne ein blockierendes Fenster zu
#  öffnen. Für das GUI-Fenster startest du direkt `07_B_Tkinter_Module_Quiz.py`.

def starte_alle_aufgaben(mit_ausgabe: bool = True) -> dict[str, object]:
    """Fuehrt alle sieben Praxisaufgaben aus und liefert ein Pruef-Dict."""
    m1 = _lade_modul("01_B_Zufallssatz_Generator.py", "a1_satz")
    m2 = _lade_modul("02_B_Verzeichnis_Scanner.py", "a2_scan")
    m3 = _lade_modul("03_B_Pip_Pakete_Versionstest.py", "a3_pip")
    m4 = _lade_modul("04_B_Passwort_Generator.py", "a4_pw")
    m5 = _lade_modul("05_B_Stoppuhr_Time.py", "a5_uhr")
    m7 = _lade_modul("07_B_Tkinter_Module_Quiz.py", "a7_quiz")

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
        print("  Fuer das GUI-Fenster direkt '07_B_Tkinter_Module_Quiz.py' ausfuehren.")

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


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Importpfad unabhängig vom Arbeitsverzeichnis:
#     Mit `os.path.dirname(os.path.abspath(__file__))` finden wir zuverlässig
#     den Ordner der laufenden Datei und sichern lokale Importe ab.
#
#  2. Testbare Architektur:
#     Weil jedes Aufgabenmodul seine Logik sauber von `input()` und GUI trennt,
#     lässt sich das gesamte Kapitel in einem einzigen Durchlauf verifizieren.
#
# ══════════════════════════════════════════════════════════════════════════════
