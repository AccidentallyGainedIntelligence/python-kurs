"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · THEORIE 3
  Datentypen in NumPy: Automatisches Mischen und Umwandeln mit astype()
══════════════════════════════════════════════════════════════════════════════

In einem NumPy-Array müssen alle Zellen denselben Datentyp haben.
Wenn wir Zahlen mischen oder bewusst umwandeln, passieren zwei wichtige Dinge:

  1. Mischen von Ganzzahl und Kommazahl:
     [ 1 ,  2.5 ,  3 ]   ──>   [ 1.0 ,  2.5 ,  3.0 ]   (alle werden float64)
     NumPy stuft automatisch hoch, damit keine Nachkommastelle verloren geht.

  2. Umwandeln mit .astype(np.int64):
     [ 1.9 ,  2.2 ,  3.8 ]   ──>   [ 1 ,  2 ,  3 ]     (hart abgeschnitten!)
     WICHTIG: NumPy rundet NICHT, sondern schneidet alles hinter dem Punkt ab.

Automatische Beispieltests (Doctests):
>>> konvertiere_zu_int([1.9, 2.2, 3.8])
([1, 2, 3], 'int64')
>>> erkenne_mischtyp([1, 2.5, 3])
'float64'
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR HOLEN UNS NUMPY INS PROGRAMM
# ──────────────────────────────────────────────────────────────────────────────

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · KOMMAZAHLEN BEWUSST IN GANZZAHLEN UMWANDELN
# ──────────────────────────────────────────────────────────────────────────────
#  In dieser Funktion zeigen wir, wie .astype() funktioniert:
#  Es erzeugt immer eine NEUE Kopie im gewünschten Zieltyp — das Original-Array
#  bleibt dabei unberührt.

def konvertiere_zu_int(werte: list[float]) -> tuple[list[int], str]:
    """Wandelt Kommazahlen per astype(np.int64) in Ganzzahlen um (ohne Runden)."""

    # Schritt 1: Wir legen zuerst ein Array aus 64-Bit-Kommazahlen an:
    #   ┌─────┬─────┬─────┐
    #   │ 1.9 │ 2.2 │ 3.8 │   (float64)
    #   └─────┴─────┴─────┘

    arr_float = np.array(werte, dtype=np.float64)


    # Schritt 2: Jetzt wandeln wir es in Ganzzahlen (int64) um.
    #   Achtung: Die Nachkommastellen fallen einfach weg (1.9 wird zu 1!):
    #   ┌─────┬─────┬─────┐
    #   │  1  │  2  │  3  │   (int64)
    #   └─────┴─────┴─────┘

    arr_int = arr_float.astype(np.int64)


    # Zum Schluss geben wir die neue Liste und den Namen des Datentyps zurück:
    return arr_int.tolist(), str(arr_int.dtype)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · AUTOMATISCHEN MISCHTYP PRÜFEN
# ──────────────────────────────────────────────────────────────────────────────
#  Wenn wir eine Liste mit gemischten Zahlen an NumPy übergeben, schauen wir
#  hier nach, auf welchen gemeinsamen Typ NumPy sich automatisch einigt.

def erkenne_mischtyp(werte: list[object]) -> str:
    """Gibt zurück, welchen gemeinsamen Datentyp NumPy automatisch wählt."""

    return str(np.array(werte).dtype)


# ──────────────────────────────────────────────────────────────────────────────
#  4 · JETZT PROBIEREN WIR ALLES LIVE IM TERMINAL AUS
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Kommazahl zu Ganzzahl (abgeschnitten!):", konvertiere_zu_int([1.9, 2.2, 3.8]))
    print("Automatischer Mischtyp bei [1, 2.5, 3]:", erkenne_mischtyp([1, 2.5, 3]))

    # Bonus – kleine Datentypen sparen Speicher (z. B. uint8 für Bild-Pixel):
    #   uint8 speichert nur ganze Zahlen von 0 bis 255 (1 Byte pro Zahl).
    #   Mit np.iinfo(...) fragen wir den kleinsten und größten erlaubten Wert ab:
    print("Erlaubter Bereich von uint8:", np.iinfo(np.uint8).min, "bis", np.iinfo(np.uint8).max)


# ══════════════════════════════════════════════════════════════════════════════
#  GLOSSAR & ABKÜRZUNGEN IN DIESER DATEI (einmalig zum Nachschlagen)
# ══════════════════════════════════════════════════════════════════════════════
#
#  Datentypen in NumPy
#    int64      │ 64-Bit-Ganzzahl (ohne Nachkommastellen, 8 Bytes pro Zahl).
#    float64    │ 64-Bit-Kommazahl ("Floating Point", 8 Bytes pro Zahl).
#    uint8      │ "Unsigned 8-Bit Integer" – nur positive Zahlen von 0 bis 255.
#
#  Methoden & Hilfsfunktionen
#    .astype()  │ Erzeugt eine neue Kopie des Arrays in einem anderen Datentyp.
#    np.iinfo() │ "Integer Info" – zeigt Minimal- und Maximalwert eines Ganzzahl-Typs.
#    tuple      │ Feste, unveränderliche Klammer-Sammlung mehrerer Rückgabewerte.
#    __main__   │ Interner Name für die Datei, die wir gerade direkt starten.
#
# ══════════════════════════════════════════════════════════════════════════════
