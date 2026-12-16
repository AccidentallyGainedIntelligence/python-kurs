"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · THEORIE 2
  Welche Eigenschaften (Attribute) jedes NumPy-Array über sich selbst kennt
══════════════════════════════════════════════════════════════════════════════

Wenn wir im Beruf eine unbekannte Datentabelle bekommen, verschaffen wir uns
zuerst einen Überblick: Wie viele Zeilen und Spalten hat sie, und wie viel
Arbeitsspeicher belegt sie überhaupt?

Genau das können wir jedes NumPy-Array direkt fragen — hier unser Beispiel:

              Spalte 0   Spalte 1   Spalte 2
            ┌──────────┬──────────┬──────────┐
  Zeile 0   │    1     │    2     │    3     │   jede Zahl braucht 8 Bytes
            ├──────────┼──────────┼──────────┤
  Zeile 1   │    4     │    5     │    6     │   6 Zahlen x 8 Bytes = 48 Bytes
            └──────────┴──────────┴──────────┘

──────────────────────────────────────────────────────────────────────────────
  KURZES GLOSSAR VORAB (damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  .shape     │ Form des Arrays als Tupel, z. B. (2, 3) für 2 Zeilen, 3 Spalten.
  .ndim      │ "Number of Dimensions" – Anzahl der Richtungen (Achsen).
  .dtype     │ "Data Type" – gemeinsamer Datentyp aller Zellen, z. B. int64.
  .size      │ Gesamtanzahl aller Zahlen im Array (Zeilen x Spalten).
  .itemsize  │ Speicherbedarf einer einzelnen Zahl in Bytes (int64 = 8 Bytes).
  .strides   │ Sprungweiten in Bytes pro Richtung im Arbeitsspeicher.
  int64      │ 64-Bit-Ganzzahl ("Integer"): belegt exakt 8 Bytes im Speicher.
  dict       │ "Dictionary" – Wörterbuch aus Name-Wert-Paaren.
  .items()   │ Liefert alle (Name, Wert)-Paare eines Wörterbuchs für Schleifen.
  __main__   │ Interner Name für die Datei, die wir gerade direkt starten.

Automatische Beispieltests (Doctests):
>>> info = inspiziere_array(np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64))
>>> (info["shape"], info["ndim"], info["size"], info["itemsize"], info["gesamt_bytes"])
((2, 3), 2, 6, 8, 48)
>>> info["strides"]
(24, 8)
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR STARTEN UND HOLEN UNS NUMPY INS PROGRAMM
# ──────────────────────────────────────────────────────────────────────────────
#  Nachdem wir die Begriffe vorab geklärt haben, laden wir zuerst NumPy
#  unter seinem gewohnten Kurznamen "np".

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR BAUEN EINEN STECKBRIEF FÜR BELIEBIGE ARRAYS
# ──────────────────────────────────────────────────────────────────────────────
#  Als Nächstes schreiben wir eine kleine Funktion namens "inspiziere_array".
#  Egal welche Tabelle wir ihr übergeben: Sie liest alle sechs wichtigen
#  Eigenschaften aus und liefert uns einen fertigen Steckbrief als Wörterbuch.

def inspiziere_array(arr: np.ndarray) -> dict[str, object]:
    """Erstellt einen übersichtlichen Steckbrief zu Form und Speicher eines Arrays."""

    # Bevor wir die Werte zurückgeben, werfen wir kurz einen Blick hinter die
    # Kulissen auf ".strides". Im Arbeitsspeicher liegen unsere sechs Zahlen
    # nämlich alle flach hintereinander in einer Reihe:
    #
    #   [  1  |  2  |  3  |  4  |  5  |  6  ]
    #    <--- 24 Bytes --->
    #    Sprung zur nächsten Zeile: 3 Zahlen x 8 Bytes = 24 Bytes
    #    <8 B>
    #    Sprung zur nächsten Spalte: 1 Zahl = 8 Bytes
    #
    # Genau dieses Zahlenpaar (24, 8) verrät uns NumPy über arr.strides.

    return {
        "shape": arr.shape,                  # Tabellenform: (2 Zeilen, 3 Spalten)
        "ndim": arr.ndim,                    # Anzahl Dimensionen: 2 (Tabelle)
        "dtype": str(arr.dtype),             # Datentyp als Text: "int64"
        "size": arr.size,                    # Gesamtanzahl der Zahlen: 6
        "itemsize": arr.itemsize,            # Bytes für genau EINE Zahl: 8
        "gesamt_bytes": arr.size * arr.itemsize,  # Gesamtspeicher: 6 x 8 = 48 Bytes
        "strides": arr.strides,              # Speicherschritte: (24, 8)
    }


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ZUM ABSCHLUSS TESTEN WIR UNSEREN STECKBRIEF IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────
#  Jetzt probieren wir das Ganze direkt aus. Dieser Block läuft nur dann,
#  wenn wir diese Datei selbst über Play starten.

if __name__ == "__main__":
    # Zuerst legen wir unsere 2x3-Beispieltabelle aus 64-Bit-Ganzzahlen an:
    matrix = np.array([[1, 2, 3], [4, 5, 6]], dtype=np.int64)

    # Anschließend gehen wir jeden Eintrag des Steckbriefs der Reihe nach durch
    # und lassen uns das Ergebnis übersichtlich im Terminal ausgeben:
    for schluessel, wert in inspiziere_array(matrix).items():
        print(f"  {schluessel}: {wert}")
