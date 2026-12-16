"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · THEORIE 1
  Warum wir NumPy-Arrays statt normaler Python-Listen nutzen
══════════════════════════════════════════════════════════════════════════════

Stell dir vor, wir werten in einer Firma tausende Tagesumsätze oder Messwerte
aus. Dafür brauchen wir eine saubere Ablage im Arbeitsspeicher.

Genau hier liegt der Unterschied — auf einen Blick:

  Normale Python-Liste (gemischt, einzeln verstreut):
  ┌──────┐    ┌─────────┐    ┌──────┐
  │  10  │    │ "Hallo" │    │  3.5 │    Jedes Feld braucht Extra-Infos.
  └──────┘    └─────────┘    └──────┘    Bei 1 Mio. Zahlen wird das träge.

  NumPy-Array (einheitlicher Typ, eng aneinander):
  ┌────┬────┬────┬────┬────┬────┐
  │ 10 │ 20 │ 30 │ 40 │ 50 │ 60 │        Alle Zahlen liegen dicht am Stück.
  └────┴────┴────┴────┴────┴────┘        Rechnen geht 10- bis 100-mal schneller!

Automatische Beispieltests (Doctests):
>>> erstelle_basis_arrays()["nullen_shape"]
(2, 3)
>>> erstelle_basis_arrays()["bereich"]
[0, 2, 4, 6, 8]
>>> erstelle_basis_arrays()["dimensionen"]
{'1d': 1, '2d': 2, '3d': 3}
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR HOLEN UNS NUMPY INS PROGRAMM
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst laden wir die Bibliothek NumPy. Mit "as np" geben wir ihr den
#  weltweit üblichen Kurznamen "np", damit wir später weniger tippen müssen.

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR BAUEN UNSERE ERSTEN VIER ARRAYS (SCHRITT FÜR SCHRITT)
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt legen wir eine kleine Funktion an, in der wir die vier häufigsten
#  Bauweisen nacheinander ausprobieren.
#
#  Hinweis zur Signatur  -> dict[str, object]:
#    Eine freundliche Lesehilfe für uns Menschen: Am Ende liefert unsere
#    Funktion ein Wörterbuch (dict) mit Text-Namen (str) und gemischten Werten.

def erstelle_basis_arrays() -> dict[str, object]:
    """Erstellt vier typische Basis-Arrays und gibt ihre Eckdaten zurück."""

    # ▸ Schritt 1: Ein 1D-Array (eine einfache Reihe)
    #   Genau so speichern wir im Alltag z. B. eine einzelne Excel-Spalte
    #   oder die Tagesumsätze von drei Tagen hintereinander:
    #
    #     ┌────┬────┬────┐
    #     │ 10 │ 20 │ 30 │    1 Richtung = 1D
    #     └────┴────┴────┘

    arr_1d = np.array([10, 20, 30])


    # ▸ Schritt 2: Eine leere 2D-Tabelle voller Nullen
    #   Die Angabe (2, 3) bedeutet schlicht: 2 Zeilen und 3 Spalten.
    #   So ein Null-Gerüst bereiten wir oft als leere Vorlage vor, bevor wir
    #   später echte Mess- oder Auswertungsdaten eintragen:
    #
    #     ┌─────┬─────┬─────┐
    #     │ 0.0 │ 0.0 │ 0.0 │   Zeile 0
    #     ├─────┼─────┼─────┤
    #     │ 0.0 │ 0.0 │ 0.0 │   Zeile 1
    #     └─────┴─────┴─────┘   Zeilen + Spalten = 2D

    arr_2d = np.zeros((2, 3))


    # ▸ Schritt 3: Ein 3D-Array voller Einsen
    #   Die Angabe (2, 2, 2) stapelt zwei kleine 2x2-Tabellen übereinander.
    #   Das nutzen wir z. B., wenn dieselbe Tabelle für mehrere Tage vorliegt
    #   oder bei einem Bild für die drei Farbkanäle Rot, Grün und Blau:
    #
    #     Schicht 0          Schicht 1
    #     ┌─────┬─────┐      ┌─────┬─────┐
    #     │ 1.0 │ 1.0 │      │ 1.0 │ 1.0 │
    #     ├─────┼─────┤      ├─────┼─────┤
    #     │ 1.0 │ 1.0 │      │ 1.0 │ 1.0 │
    #     └─────┴─────┘      └─────┴─────┘

    arr_3d = np.ones((2, 2, 2))


    # ▸ Schritt 4: Zahlenreihe automatisch erzeugen statt abtippen
    #   Mit np.arange(0, 10, 2) sagen wir: Starte bei 0, stoppe VOR 10,
    #   und gehe immer in 2er-Schritten weiter (ideal für Zeitintervalle):
    #
    #     0 ──(+2)── 2 ──(+2)── 4 ──(+2)── 6 ──(+2)── 8   (vor 10 ist Schluss)

    bereich = np.arange(0, 10, 2)


    # ▸ Schritt 5: Ergebnisse ordentlich in ein Wörterbuch packen
    #   Zum Abschluss sammeln wir die wichtigsten Eckdaten unter klaren Namen,
    #   damit wir sie unten im Terminal direkt prüfen können.

    return {
        "nullen_shape": arr_2d.shape,       # Tabellenform: (2 Zeilen, 3 Spalten)
        "bereich": bereich.tolist(),        # Zurück als normale Python-Liste
        "dimensionen": {                    # Wie viele Richtungen hat jedes Array?
            "1d": arr_1d.ndim,
            "2d": arr_2d.ndim,
            "3d": arr_3d.ndim,
        },
    }


# ──────────────────────────────────────────────────────────────────────────────
#  3 · JETZT PROBIEREN WIR ALLES LIVE IM TERMINAL AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Dieser Block läuft nur, wenn wir diese Datei direkt über Play starten
#  (und nicht, wenn eine andere Datei unsere Funktion nur importiert).

if __name__ == "__main__":
    print("Basis-Arrays:", erstelle_basis_arrays())

    # Kleiner Bonus zum Abschluss: np.linspace(0, 1, 5)
    # Wir teilen die Strecke von 0 bis einschließlich 1 in 5 gleiche Punkte
    # (sehr hilfreich z. B. für Skalen oder Prozent-Marken in Diagrammen):
    #
    #     │────────│────────│────────│────────│
    #    0.0     0.25      0.5     0.75      1.0

    print("np.linspace(0, 1, 5):", np.linspace(0, 1, 5))


# ══════════════════════════════════════════════════════════════════════════════
#  GLOSSAR & ABKÜRZUNGEN IN DIESER DATEI (einmalig zum Nachschlagen)
# ══════════════════════════════════════════════════════════════════════════════
#
#  Bibliothek & Datentypen
#    NumPy      │ "Numerical Python" – Standard-Bibliothek für Daten-Tabellen.
#    np         │ Weltweit üblicher Kurzname beim Import ("import numpy as np").
#    ndarray    │ "N-dimensional Array" – der eigentliche Typ eines NumPy-Arrays.
#    1D / 2D    │ 1-dimensional (einfache Reihe) / 2-dimensional (Tabelle).
#    3D         │ 3-dimensional (mehrere Tabellen übereinander gestapelt).
#
#  Python-Grundwörter
#    def        │ Schlüsselwort ("define"), mit dem wir eine Funktion anlegen.
#    dict       │ "Dictionary" – Wörterbuch aus Name-Wert-Paaren, z. B. {"a": 1}.
#    str        │ "String" – Zeichenkette bzw. Text in Anführungszeichen.
#    object     │ Allgemeinster Typ in Python (Wert darf beliebigen Typ haben).
#    __main__   │ Interner Name für die Datei, die wir gerade direkt starten.
#
#  Array-Eigenschaften & Methoden
#    .shape     │ Eigenschaft (Attribut): Größe je Dimension, z. B. (2, 3).
#    .ndim      │ "Number of Dimensions" – Anzahl der Dimensionen (Achsen).
#    .tolist()  │ Methode: wandelt ein NumPy-Array zurück in eine Python-Liste.
#
# ══════════════════════════════════════════════════════════════════════════════
