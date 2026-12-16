"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · PRAXIS-SAMMELSTARTDATEI
  Alle NumPy-Praxisaufgaben mit einem einzigen Aufruf ausführen und prüfen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Alle sieben Praxismodule dieses Kapitels dynamisch über ihren Dateipfad
     laden, obwohl ihre Dateinamen mit Ziffern beginnen.
  2. Sämtliche sechs Hauptaufgaben und drei Zusatzaufgaben gemeinsam starten
     und ihre Kernergebnisse gebündelt prüfen.
  3. Verstehen, wie ein zentraler Test-Runner einzelne Fachmodule sauber
     voneinander trennt und dennoch an einem Ort bündelt.

Stell dir vor, wir haben unsere sieben NumPy-Aufgaben sauber in einzelne
Dateien aufgeteilt. Statt jede Datei einzeln anzuklicken, bauen wir uns eine
zentrale Leitstelle, die alle Module der Reihe nach lädt und testet:

  ┌───────────────────────┐      ┌──────────────────────────────┐
  │ 00_B_Alle_Aufgaben.py │ ──┬─>│ 01_B_Benchmark_...           │
  │ (Zentraler Start)     │   ├─>│ 02_B_Array_Umkehren.py       │
  └───────────────────────┘   └─>│ ... bis 07_B_Zusatz_...      │
                                 └──────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  importlib.util │ Werkzeug aus der Python-Standardbibliothek, um Dateien über
                 │ ihren exakten Dateipfad zu laden (auch wenn sie mit Ziffern
                 │ beginnen, was beim normalen "import" nicht erlaubt ist).

  __file__       │ Enthält automatisch den Pfad dieser Python-Datei selbst,
                 │ sodass wir Nachbardateien im selben Ordner sicher finden.

  dict           │ Wörterbuch aus Schlüssel-Wert-Paaren, in dem wir alle
                 │ Prüfergebnisse der Aufgaben ordentlich sammeln.

  __main__       │ Pythons interner Name für die Datei, die wir gerade selbst
                 │ über Play gestartet haben (und nicht nur importieren).

Automatische Beispieltests (Doctests):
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

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN UNSERE WERKZEUGE UND MERKEN UNS DEN AKTUELLEN ORDNER
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst holen wir uns importlib.util zum dynamischen Laden, os für sichere
#  Dateipfade und numpy als "np". Danach ermitteln wir den Ordner dieser Datei.

import importlib.util
import os
import numpy as np

_ORDNER = os.path.dirname(os.path.abspath(__file__))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · HILFSFUNKTION: NUMMERIERTE AUFGABEN-DATEIEN SAUBER LADEN
# ──────────────────────────────────────────────────────────────────────────────
#  Weil Python-Modulnamen nicht mit einer Ziffer wie "01_" beginnen dürfen,
#  laden wir jede Datei über ihren vollständigen Pfad mit importlib.util.

def _lade_modul(dateiname: str, modulname: str):
    """Lädt eine nummerierte Aufgaben-Datei sauber über ihren Dateipfad."""
    pfad = os.path.join(_ORDNER, dateiname)
    spec = importlib.util.spec_from_file_location(modulname, pfad)
    assert spec is not None and spec.loader is not None
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ALLE SIEBEN NUMPY-MODULE GEMEINSAM AUSFÜHREN UND AUSWERTEN
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt laden wir alle sieben B-Dateien dieses Ordners, rufen ihre Funktionen
#  mit klaren Beispieldaten auf und bündeln alle Prüfergebnisse in einem dict.

def starte_alle_aufgaben(mit_ausgabe: bool = True) -> dict[str, object]:
    """Führt alle Praxisaufgaben dieses Kapitels aus und liefert ein Prüf-Dict."""
    m1 = _lade_modul("01_B_Benchmark_Listen_vs_NumPy.py", "k13_a1")
    m2 = _lade_modul("02_B_Array_Umkehren.py", "k13_a2")
    m3 = _lade_modul("03_B_Nullrand_Hinzufuegen.py", "k13_a3")
    m4 = _lade_modul("04_B_Gemeinsame_Elemente.py", "k13_a4")
    m5 = _lade_modul("05_B_Zufalls_2D_Array_4x12.py", "k13_a5")
    m6 = _lade_modul("06_B_Wissenschaftliche_Notation_Unterdruecken.py", "k13_a6")
    m7 = _lade_modul("07_B_Zusatz_Spalten_und_Mengendifferenz.py", "k13_a7")

    # Zuerst lassen wir alle sechs Hauptaufgaben durchlaufen:
    bench = m1.vergleiche_laufzeiten(20_000)
    umgekehrt = m2.kehre_array_um(m2.STANDARD_ARRAY)
    mit_rand = m3.fuege_nullrand_hinzu(np.ones((2, 3)))
    gemeinsam = m4.finde_gemeinsame_elemente(m4.ARRAY_1, m4.ARRAY_2).tolist()
    matrix_4x12 = m5.erstelle_zufallsmatrix_4x12(seed=77)
    text_ohne_exp = m6.formatiere_ohne_wissenschaftliche_notation()

    # Danach prüfen wir die drei Zusatzaufgaben zu Spalten und Mengendifferenz:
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


# ──────────────────────────────────────────────────────────────────────────────
#  4 · DIREKTSTART IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    starte_alle_aufgaben(mit_ausgabe=True)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Modularisierung und zentraler Einstiegspunkt:
#     Einzelne Fachaufgaben gehören in kleine, übersichtliche Module; eine
#     zentrale Startdatei bündelt Ausführung und automatisierte Prüfung.
#
#  2. Dynamisches Laden mit importlib.util:
#     Dateinamen mit führenden Ziffern sind keine gültigen Python-Bezeichner
#     für das import-Schlüsselwort, lassen sich aber über ihren Dateipfad mit
#     importlib.util.spec_from_file_location() sauber als Modul laden.
#
#  3. Schutz durch if __name__ == "__main__":
#     Ausgaben im Hauptblock laufen nur beim direkten Start der Datei, sodass
#     automatisierte Tests die Funktion gezielt mit mit_ausgabe=False prüfen.
#
# ══════════════════════════════════════════════════════════════════════════════
