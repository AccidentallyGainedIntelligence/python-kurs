"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · PRAXIS-SAMMELDATEI
  Alle 11 Praxisaufgaben zu Funktionen in einem Durchlauf prüfen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Alle 7 Hauptaufgaben und 4 Zusatzaufgaben aus `Praxis/` dynamisch laden
     und gemeinsam ausführen.
  2. Verstehen, wie Python Dateien mit führenden Ziffern (`01_...`) über
     `importlib.util` als Modul einbindet.
  3. Einen kompakten Gesamtüberblick über alle Funktionen aus Kapitel 08 erhalten.

Normalerweise können wir `import 01_B_Multipliziere` nicht direkt schreiben,
weil Python-Modulnamen nicht mit einer Ziffer beginnen dürfen. Mit
`spec_from_file_location` laden wir die nummerierten Dateien dennoch sauber ein:

  Dateipfad (`01_B_...py`) ──▶ spec_from_file_location ──▶ Modul-Objekt `m01`
                                                                 │
                                                                 ▼
                                                      m01.multipliziere(4, 8)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Path       │ Klasse aus `pathlib`, mit der wir Dateipfade betriebssystem-
             │ unabhängig zusammensetzen (`BASE_DIR / dateiname`).

  __file__   │ Eingebaute Variable mit dem genauen Dateipfad des laufenden
             │ Skripts – `.parent` liefert den zugehörigen Ordner.

  importlib  │ Standard-Bibliothek zum programmatischen Laden von Python-
             │ Modulen, auch wenn der Dateiname mit einer Zahl beginnt.

  assert     │ Prüft eine Bedingung zur Laufzeit und bricht bei einem Fehler
             │ sofort mit klarer Meldung ab (hier: Modul-Spezifikation existiert).
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

BASE_DIR = Path(__file__).parent


# ──────────────────────────────────────────────────────────────────────────────
#  1 · HILFSFUNKTION ZUM DYNAMISCHEN LADEN DER EINZELDATEIEN
# ──────────────────────────────────────────────────────────────────────────────
#  Jede Praxisaufgabe liegt in einer eigenen Datei. Unsere Hilfsfunktion baut
#  aus dem Dateinamen den vollständigen Pfad, erzeugt eine Modul-Spezifikation
#  und führt das Modul einmal aus, damit alle Funktionen abrufbar sind.

def _lade_modul(dateiname: str):
    """Lädt eine nummerierte Aufgaben-Datei dynamisch als Python-Modul."""
    pfad = BASE_DIR / dateiname
    spec = spec_from_file_location(pfad.stem, pfad)
    assert spec is not None and spec.loader is not None
    modul = module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


# ──────────────────────────────────────────────────────────────────────────────
#  2 · KOMPLETT-DURCHLAUF ALLER 11 AUFGABEN IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt laden wir alle 11 B-Dateien und rufen jeweils die zentrale Funktion mit
#  einem typischen Testfall auf, um alle Ergebnisse auf einen Blick zu sehen.

if __name__ == "__main__":
    m01 = _lade_modul("01_B_Multipliziere.py")
    m02 = _lade_modul("02_B_Max_Index.py")
    m03 = _lade_modul("03_B_Anzahl_Vokale.py")
    m04 = _lade_modul("04_B_Stern_Muster.py")
    m05 = _lade_modul("05_B_Fibonacci_Sequenz.py")
    m06 = _lade_modul("06_B_Primzahl_Pruefung.py")
    m07 = _lade_modul("07_B_Primzahlen_bis_Maximum.py")
    m08 = _lade_modul("08_B_Zusatz_Durchschnitt_Args.py")
    m09 = _lade_modul("09_B_Zusatz_Fakultaet.py")
    m10 = _lade_modul("10_B_Zusatz_Stimmen_Prozente.py")
    m11 = _lade_modul("11_B_Zusatz_Sudoku_Zeile.py")

    print("=== Kapitel 08: Funktionen (Alle 11 Aufgaben) ===")
    print("\n1) multipliziere(4, 8) & multipliziere(13):")
    m01.multipliziere(4, 8)
    m01.multipliziere(13)

    print("\n2) max_index([5, 14, 7, 14, 1]):", m02.max_index([5, 14, 7, 14, 1]))
    print("3) anzahl_vokale:", m03.anzahl_vokale("Programmieren macht richtig Freude!"))
    print("\n4) stern_muster(5):")
    m04.stern_muster(5)
    print("\n5) fibonacci_bis(34):")
    m05.fibonacci_bis(34)
    print("\n6) ist_primzahl(23):", m06.ist_primzahl(23))
    print("7) primzahlen_bis(25):")
    m07.primzahlen_bis(25)
    print("\nZusatz 1) durchschnitt(12, 18, 30):", m08.durchschnitt(12, 18, 30))
    print("Zusatz 2) fakultaet(4):", m09.fakultaet(4))
    print("\nZusatz 3) werte_stimmen_aus:")
    m10.werte_stimmen_aus(m10.STIMMEN_BEISPIEL)
    print("\nZusatz 4) ist_gueltige_sudoku_zeile:", m11.ist_gueltige_sudoku_zeile([8, 2, 7, 1, 5, 4, 3, 9, 6]))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Modularer Aufbau:
#     Jede Teilaufgabe liegt in einer eigenen Datei und bleibt über
#     `if __name__ == "__main__":` sowohl einzeln als auch per Import nutzbar.
#
#  2. Dynamisches Laden mit `importlib`:
#     Wenn Dateinamen mit Ziffern beginnen, lassen sie sich per
#     `spec_from_file_location` und `exec_module` trotzdem sauber als Modul laden.
#
# ══════════════════════════════════════════════════════════════════════════════
