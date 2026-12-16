"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 13 · THEORIE 3
  Datentypen in NumPy: Automatisches Mischen und Umwandeln mit astype()
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie NumPy gemischte Zahlen automatisch auf einen gemeinsamen
     Datentyp hochstuft (implizite Typkonvertierung).
  2. Mit .astype() gezielt zwischen Datentypen wechseln und wissen, warum
     Nachkommastellen dabei abgeschnitten statt gerundet werden.
  3. Wertebereiche kleiner Datentypen wie uint8 (0 bis 255) einschätzen können.

In einem NumPy-Array müssen alle Zellen denselben Datentyp haben. Wenn wir
Zahlen mischen oder bewusst umwandeln, gelten zwei wichtige Praxisregeln:

  1. Mischen von Ganzzahl und Kommazahl:
     [ 1 ,  2.5 ,  3 ]   wird zu   [ 1.0 ,  2.5 ,  3.0 ]   (alle float64)
     NumPy stuft automatisch hoch, damit keine Nachkommastelle verloren geht.

  2. Umwandeln mit .astype(np.int64):
     [ 1.9 ,  2.2 ,  3.8 ]   wird zu   [ 1 ,  2 ,  3 ]     (hart abgeschnitten!)
     WICHTIG: NumPy rundet NICHT, sondern schneidet alles hinter dem Punkt ab.

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  int64      │ Eine 64-Bit-Ganzzahl ohne Nachkommastellen (8 Bytes pro Zahl) –
             │ der Standard-Ganzzahltyp von NumPy auf modernen Rechnern.

  float64    │ Eine 64-Bit-Kommazahl ("Floating Point", ebenfalls 8 Bytes) –
             │ damit lassen sich Preise, Messwerte und Nachkommastellen abbilden.

  uint8      │ Steht für "Unsigned 8-Bit Integer": speichert nur ganze Zahlen
             │ von 0 bis 255 in 1 Byte – perfekt zum Sparen, z. B. bei Pixeln.

  .astype()  │ Eine Methode, mit der wir ein Array gezielt in einen anderen
             │ Datentyp umwandeln; dabei entsteht immer eine sichere neue Kopie.

  np.iinfo() │ Steht für "Integer Info" und zeigt uns auf Knopfdruck die kleinste
             │ und größte Zahl, die ein Ganzzahl-Typ überhaupt fassen kann.

  tuple      │ Eine feste, unveränderliche Sammlung in runden Klammern – ideal,
             │ wenn eine Funktion mehrere Ergebnisse als kleines Paket liefert.

  __main__   │ Pythons interner Name für die Datei, die wir gerade selbst über
             │ Play gestartet haben (im Gegensatz zu nur importierten Dateien).

Automatische Beispieltests (Doctests):
>>> konvertiere_zu_int([1.9, 2.2, 3.8])
([1, 2, 3], 'int64')
>>> erkenne_mischtyp([1, 2.5, 3])
'float64'
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR STARTEN UND HOLEN UNS NUMPY INS PROGRAMM
# ──────────────────────────────────────────────────────────────────────────────

import numpy as np


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR WANDELN KOMMAZAHLEN BEWUSST IN GANZZAHLEN UM
# ──────────────────────────────────────────────────────────────────────────────
#  Schauen wir uns zuerst an, wie .astype() arbeitet. Das Schöne daran:
#  Unser ursprüngliches Array bleibt völlig heil, denn NumPy legt für den
#  neuen Datentyp immer eine saubere Kopie an.

def konvertiere_zu_int(werte: list[float]) -> tuple[list[int], str]:
    """Wandelt Kommazahlen per astype(np.int64) in Ganzzahlen um (ohne Runden)."""

    # Zuerst packen wir unsere Eingabewerte in ein Kommazahlen-Array:
    #   ┌─────┬─────┬─────┐
    #   │ 1.9 │ 2.2 │ 3.8 │   (float64)
    #   └─────┴─────┴─────┘

    arr_float = np.array(werte, dtype=np.float64)


    # Jetzt wandeln wir dieses Array in Ganzzahlen (int64) um. Achte dabei
    # genau auf die 1.9: Sie wird NICHT auf 2 gerundet, sondern hart zu 1:
    #   ┌─────┬─────┬─────┐
    #   │  1  │  2  │  3  │   (int64)
    #   └─────┴─────┴─────┘

    arr_int = arr_float.astype(np.int64)


    # Zum Schluss geben wir die fertige Python-Liste plus den Namen des
    # neuen Datentyps als kleines Zweier-Paket (Tupel) zurück:
    return arr_int.tolist(), str(arr_int.dtype)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · UND WAS PASSIERT, WENN WIR ZAHLEN EINFACH MISCHEN?
# ──────────────────────────────────────────────────────────────────────────────
#  In dieser zweiten kleinen Funktion übergeben wir NumPy eine gemischte Liste
#  und schauen nach, auf welchen gemeinsamen Datentyp es sich automatisch einigt.

def erkenne_mischtyp(werte: list[object]) -> str:
    """Gibt zurück, welchen gemeinsamen Datentyp NumPy automatisch wählt."""

    return str(np.array(werte).dtype)


# ──────────────────────────────────────────────────────────────────────────────
#  4 · ZUM ABSCHLUSS PROBIEREN WIR ALLES LIVE IM TERMINAL AUS
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("Kommazahl zu Ganzzahl (abgeschnitten!):", konvertiere_zu_int([1.9, 2.2, 3.8]))
    print("Automatischer Mischtyp bei [1, 2.5, 3]:", erkenne_mischtyp([1, 2.5, 3]))

    # Als kleinen Praxis-Ausblick prüfen wir noch uint8 — diesen winzigen
    # 1-Byte-Datentyp nutzt man oft für Bild-Pixel, weil er von 0 bis 255 reicht:
    print("Erlaubter Bereich von uint8:", np.iinfo(np.uint8).min, "bis", np.iinfo(np.uint8).max)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Implizite Typkonvertierung (Upcasting):
#     Weil ein ndarray streng homogen ist, wählt NumPy beim Mischen von int und
#     float automatisch den allgemeineren Datentyp (float64), um Informations-
#     verlust zu vermeiden.
#
#  2. Explizite Typkonvertierung mit .astype(zieltyp):
#     .astype() verändert niemals das bestehende Array, sondern liefert immer
#     eine neue Kopie zurück. Bei der Umwandlung von float nach int werden
#     Nachkommastellen abgeschnitten (Trunkierung), nicht mathematisch gerundet.
#
#  3. Feste Bitbreiten und Überlaufgefahr:
#     Kompakte Typen wie uint8 (1 Byte, Wertebereich 0 bis 255) sparen erheblich
#     Speicher, erfordern aber Aufmerksamkeit für Bereichsgrenzen (np.iinfo).
#
# ══════════════════════════════════════════════════════════════════════════════
