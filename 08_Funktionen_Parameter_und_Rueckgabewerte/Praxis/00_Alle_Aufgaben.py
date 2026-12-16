"""
Kapitel 08 – Praxis: Sammeldatei `00_Alle_Aufgaben.py` (Funktionen, Parameter und Rückgabewerte).

Importiert alle 7 Hauptaufgaben und 4 Zusatzaufgaben aus den modularen Einzeldateien
in `Praxis/` und führt einen kompakten Komplett-Durchlauf aus.
"""

from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

BASE_DIR = Path(__file__).parent


def _lade_modul(dateiname: str):
    """Lädt eine nummerierte Aufgaben-Datei dynamisch als Python-Modul."""
    pfad = BASE_DIR / dateiname
    spec = spec_from_file_location(pfad.stem, pfad)
    assert spec is not None and spec.loader is not None
    modul = module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


if __name__ == "__main__":
    m01 = _lade_modul("01_Multipliziere.py")
    m02 = _lade_modul("02_Max_Index.py")
    m03 = _lade_modul("03_Anzahl_Vokale.py")
    m04 = _lade_modul("04_Stern_Muster.py")
    m05 = _lade_modul("05_Fibonacci_Sequenz.py")
    m06 = _lade_modul("06_Primzahl_Pruefung.py")
    m07 = _lade_modul("07_Primzahlen_bis_Maximum.py")
    m08 = _lade_modul("08_Zusatz_Durchschnitt_Args.py")
    m09 = _lade_modul("09_Zusatz_Fakultaet.py")
    m10 = _lade_modul("10_Zusatz_Stimmen_Prozente.py")
    m11 = _lade_modul("11_Zusatz_Sudoku_Zeile.py")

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
