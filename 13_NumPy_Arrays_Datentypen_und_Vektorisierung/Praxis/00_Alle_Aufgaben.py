"""Kapitel 13 – Sammel-Startdatei ``00_Alle_Aufgaben.py`` (NumPy).

Fuehrt alle sechs Hauptaufgaben und die drei Zusatzaufgaben gebuendelt aus
und prueft die Ergebnisse per Doctest.

>>> res = starte_alle_aufgaben(mit_ausgabe=False)
>>> res["aufgabe_2_erstes_und_letztes"]
(33, 10)
>>> res["aufgabe_3_shape"]
(4, 5)
>>> res["aufgabe_4_gemeinsam"]
[5, 9, 11]
>>> res["aufgabe_5_shape"]
(4, 12)
>>> "e-" not in res["aufgabe_6_text"].lower()
True
>>> res["zusatz_3_differenz"]
[10, 20, 60]
"""

# -----------------------------------------------------------------------------
# Importe (Standardbibliothek und NumPy)
# -----------------------------------------------------------------------------
import importlib.util
import os
import numpy as np

# Konstante fuer das Verzeichnis, in dem diese Datei (`00_Alle_Aufgaben.py`) liegt:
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
    m1 = _lade_modul("01_Benchmark_Listen_vs_NumPy.py", "k13_a1")
    m2 = _lade_modul("02_Array_Umkehren.py", "k13_a2")
    m3 = _lade_modul("03_Nullrand_Hinzufuegen.py", "k13_a3")
    m4 = _lade_modul("04_Gemeinsame_Elemente.py", "k13_a4")
    m5 = _lade_modul("05_Zufalls_2D_Array_4x12.py", "k13_a5")
    m6 = _lade_modul("06_Wissenschaftliche_Notation_Unterdruecken.py", "k13_a6")
    m7 = _lade_modul("07_Zusatz_Spalten_und_Mengendifferenz.py", "k13_a7")

    # Hauptaufgaben 1 bis 6 ausfuehren:
    bench = m1.vergleiche_laufzeiten(20_000)
    umgekehrt = m2.kehre_array_um(m2.STANDARD_ARRAY)
    mit_rand = m3.fuege_nullrand_hinzu(np.ones((2, 3)))
    gemeinsam = m4.finde_gemeinsame_elemente(m4.ARRAY_1, m4.ARRAY_2).tolist()
    matrix_4x12 = m5.erstelle_zufallsmatrix_4x12(seed=77)
    text_ohne_exp = m6.formatiere_ohne_wissenschaftliche_notation()

    # Zusatzaufgaben 1 bis 3 ausfuehren:
    spalte3 = m7.extrahiere_dritte_spalte(
        np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
    ).tolist()
    ersetzt = m7.ersetze_zweite_spalte(
        np.array([[15, 28, 61], [74, 19, 33], [42, 85, 57]]),
        np.array([[99, 99, 99]]),
    ).tolist()
    differenz = m7.entferne_elemente(
        np.array([10, 20, 30, 40, 50, 60]),
        np.array([30, 40, 50, 70, 80, 90]),
    ).tolist()

    if mit_ausgabe:
        print("=== Aufgabe 1: Benchmark Listen vs. NumPy (n=20.000) ===")
        print(f"  NumPy ist {bench['faktor']:.1f}-mal so schnell wie Python-Listen.")
        print("\n=== Aufgabe 2: Array umkehren ===")
        print(" ", umgekehrt)
        print("\n=== Aufgabe 3: Nullrand (4x5) ===")
        print(mit_rand)
        print("\n=== Aufgabe 4: Gemeinsame Elemente ===")
        print(" ", gemeinsam)
        print("\n=== Aufgabe 5: 4x12 Zufallsmatrix [5, 10) ===")
        print("  Shape:", matrix_4x12.shape, "| Beispiel Zeile 0:", np.round(matrix_4x12[0, :5], 2))
        print("\n=== Aufgabe 6: Ohne wissenschaftliche Notation ===")
        print(text_ohne_exp)
        print("\n=== Zusatz 1–3 ===")
        print("  3. Spalte:", spalte3)
        print("  2. Spalte ersetzt:", ersetzt)
        print("  a ohne b:", differenz)

    return {
        "aufgabe_1_faktor": bench["faktor"],
        "aufgabe_2_erstes_und_letztes": (int(umgekehrt[0]), int(umgekehrt[-1])),
        "aufgabe_3_shape": mit_rand.shape,
        "aufgabe_4_gemeinsam": gemeinsam,
        "aufgabe_5_shape": matrix_4x12.shape,
        "aufgabe_6_text": text_ohne_exp,
        "zusatz_1_spalte3": spalte3,
        "zusatz_3_differenz": differenz,
    }


if __name__ == "__main__":
    starte_alle_aufgaben(mit_ausgabe=True)
