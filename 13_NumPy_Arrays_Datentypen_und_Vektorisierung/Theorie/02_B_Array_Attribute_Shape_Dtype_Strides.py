"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · THEORIE 2
  Welche Eigenschaften (Attribute) jedes NumPy-Array über sich selbst kennt
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die sechs wichtigsten Attribute eines NumPy-Arrays (.shape, .ndim,
     .dtype, .size, .itemsize, .strides) sicher unterscheiden können.
  2. Den exakten Speicherbedarf eines Arrays selbst berechnen können
     (size multipliziert mit itemsize).
  3. Verstehen, wie .strides die Speicherschritte zwischen Zeilen und
     Spalten im Arbeitsspeicher abbildet.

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
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  .shape     │ Zeigt uns die genaue Form der Tabelle als Klammer-Paar, z. B.
             │ (2, 3) für 2 Zeilen und 3 Spalten – ideal für den ersten Check.

  .ndim      │ Steht für "Number of Dimensions" und nennt die Anzahl der Achsen:
             │ 1 für eine flache Reihe, 2 für eine Tabelle, 3 für einen Stapel.

  .dtype     │ Steht für "Data Type" und verrät, welche Art Zahl in jeder Zelle
             │ steckt (z. B. int64 für Ganzzahlen oder float64 für Kommazahlen).

  .size      │ Zählt alle einzelnen Zellen im gesamten Array zusammen – bei einer
             │ 2x3-Tabelle also genau 6 gespeicherte Zahlen.

  .itemsize  │ Gibt an, wie viele Bytes genau EINE einzige Zahl im Arbeitsspeicher
             │ belegt; bei einer 64-Bit-Ganzzahl (int64) sind das exakt 8 Bytes.

  .strides   │ Verrät, wie viele Bytes der Computer im Speicher springen muss,
             │ um zur nächsten Zeile oder zur nächsten Spalte zu gelangen.

  int64      │ Eine 64-Bit-Ganzzahl ("Integer") ohne Nachkommastellen; sie kann
             │ riesige positive und negative Zahlen speichern und braucht 8 Bytes.

  dict       │ "Dictionary" – ein Wörterbuch aus Name-Wert-Paaren, mit dem wir
             │ mehrere Ergebnisse sauber beschriftet an einem Ort bündeln.

  .items()   │ Eine Methode auf Wörterbüchern, die uns in einer Schleife immer
             │ direkt Name und zugehörigen Wert gleichzeitig liefert.

  __main__   │ Pythons interner Name für die Datei, die wir gerade selbst über
             │ Play gestartet haben (und nicht nur aus einer anderen Datei laden).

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


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Attribute werden ohne runde Klammern abgerufen:
#     .shape (Tupel der Achsenlängen), .ndim (Anzahl der Dimensionen), .dtype
#     (Datentyp der Elemente) und .size (Gesamtanzahl aller Elemente) sind
#     Objektattribute, keine Methoden.
#
#  2. Speicherbedarf exakt berechnen:
#     Der reine Nutzdatenspeicher eines Arrays ergibt sich immer aus
#     arr.size * arr.itemsize (Gesamtanzahl der Elemente mal Bytes pro Element,
#     z. B. 6 * 8 Bytes = 48 Bytes bei einem 2x3-Array vom Typ int64).
#
#  3. Schrittweiten im Speicher (.strides):
#     .strides gibt als Tupel an, wie viele Bytes im Arbeitsspeicher übersprungen
#     werden müssen, um entlang jeder Dimension genau einen Schritt weiterzugehen
#     (bei 2x3 int64: 24 Bytes zur nächsten Zeile, 8 Bytes zur nächsten Spalte).
#
# ══════════════════════════════════════════════════════════════════════════════
