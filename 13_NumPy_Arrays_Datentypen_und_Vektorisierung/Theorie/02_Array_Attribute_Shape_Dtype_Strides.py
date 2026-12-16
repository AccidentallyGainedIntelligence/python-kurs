"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · THEORIE 2
  Welche Eigenschaften (Attribute) jedes NumPy-Array über sich selbst kennt
══════════════════════════════════════════════════════════════════════════════

Wenn wir im Beruf eine unbekannte Datentabelle bekommen, schauen wir zuerst
auf ihre Eckdaten: Wie viele Zeilen und Spalten hat sie? Wie groß ist sie?

Genau das können wir jedes NumPy-Array direkt fragen — an dieser 2x3-Tabelle:

              Spalte 0   Spalte 1   Spalte 2
            ┌──────────┬──────────┬──────────┐
  Zeile 0   │    1     │    2     │    3     │   <- jede Zahl braucht 8 Bytes
            ├──────────┼──────────┼──────────┤
  Zeile 1   │    4     │    5     │    6     │   <- 6 Zahlen x 8 Bytes = 48 Bytes
            └──────────┴──────────┴──────────┘

Automatische Beispieltests (Doctests):
>>> info = inspiziere_array(np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64))
>>> (info["shape"], info["ndim"], info["size"], info["itemsize"], info["gesamt_bytes"])
((2, 3), 2, 6, 8, 48)
>>> info["strides"]
(24, 8)
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR HOLEN UNS NUMPY INS PROGRAMM
# ──────────────────────────────────────────────────────────────────────────────
#  Wie in jedem Daten-Skript laden wir NumPy unter dem Kurznamen "np".

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR BAUEN EINEN STECKBRIEF FÜR BELIEBIGE ARRAYS
# ──────────────────────────────────────────────────────────────────────────────
#  Wir schreiben eine Funktion "inspiziere_array", der wir irgendein Array
#  übergeben können. Sie liest alle sechs wichtigen Eigenschaften aus und
#  gibt uns den fertigen Steckbrief als Wörterbuch (dict) zurück.

def inspiziere_array(arr: np.ndarray) -> dict[str, object]:
    """Erstellt einen übersichtlichen Steckbrief zu Form und Speicher eines Arrays."""

    # So liegen die 6 Zahlen unserer 2x3-Tabelle wirklich im Arbeitsspeicher:
    #
    #   [  1  |  2  |  3  |  4  |  5  |  6  ]
    #    <--- 24 Bytes --->
    #    (Sprung zur nächsten Zeile: 3 Zahlen x 8 Bytes = 24 Bytes)
    #    <8 B>
    #    (Sprung zur nächsten Spalte: 1 Zahl = 8 Bytes)
    #
    # Genau dieses Paar (24, 8) liefert uns NumPy über ".strides"!

    return {
        # Form der Tabelle als Tupel: (Anzahl Zeilen, Anzahl Spalten) -> (2, 3)
        "shape": arr.shape,

        # Anzahl der Dimensionen: 1 = Reihe, 2 = Tabelle, 3 = Stapel
        "ndim": arr.ndim,

        # Welcher Zahlentyp steckt in jeder Zelle? Hier als Text: "int64"
        "dtype": str(arr.dtype),

        # Wie viele Zahlen sind insgesamt gespeichert? Bei 2x3 sind es 6
        "size": arr.size,

        # Wie viele Bytes belegt genau EINE Zahl? Bei int64 sind es 8 Bytes
        "itemsize": arr.itemsize,

        # Gesamter Speicherverbrauch: Anzahl Zahlen x Bytes pro Zahl = 48 Bytes
        "gesamt_bytes": arr.size * arr.itemsize,

        # Sprungweiten im Arbeitsspeicher: (nächste Zeile, nächste Spalte) -> (24, 8)
        "strides": arr.strides,
    }


# ──────────────────────────────────────────────────────────────────────────────
#  3 · JETZT PROBIEREN WIR DEN STECKBRIEF LIVE IM TERMINAL AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Läuft nur, wenn wir diese Datei direkt über Play starten.

if __name__ == "__main__":
    # Wir legen unsere 2x3-Beispieltabelle aus 64-Bit-Ganzzahlen an:
    matrix = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64)

    # Danach gehen wir alle Einträge des Steckbriefs der Reihe nach durch
    # und drucken sie sauber untereinander ins Terminal:
    for schluessel, wert in inspiziere_array(matrix).items():
        print(f"  {schluessel}: {wert}")


# ══════════════════════════════════════════════════════════════════════════════
#  GLOSSAR & ABKÜRZUNGEN IN DIESER DATEI (einmalig zum Nachschlagen)
# ══════════════════════════════════════════════════════════════════════════════
#
#  Array-Eigenschaften (Attribute – ohne Klammern abrufbar)
#    .shape     │ Form des Arrays als Tupel, z. B. (2, 3) für 2 Zeilen, 3 Spalten.
#    .ndim      │ "Number of Dimensions" – Anzahl der Richtungen (Achsen).
#    .dtype     │ "Data Type" – gemeinsamer Datentyp aller Zellen, z. B. int64.
#    .size      │ Gesamtanzahl aller Elemente im Array (Zeilen x Spalten).
#    .itemsize  │ Speicherbedarf einer einzelnen Zahl in Bytes (int64 = 8 Bytes).
#    .strides   │ Sprungweiten in Bytes pro Dimension im Arbeitsspeicher.
#
#  Datentypen & Python-Begriffe
#    int64      │ 64-Bit-Ganzzahl ("Integer"): belegt exakt 8 Bytes im Speicher.
#    dict       │ "Dictionary" – Wörterbuch aus Name-Wert-Paaren.
#    .items()   │ Liefert alle (Name, Wert)-Paare eines Wörterbuchs für Schleifen.
#    __main__   │ Interner Name für die Datei, die wir gerade direkt starten.
#
# ══════════════════════════════════════════════════════════════════════════════
