"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 04 · THEORIE 2
  Sammlungen im Überblick, Listen (list) und 2D-/3D-Matrizen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die vier wichtigsten Sammlungs-Datentypen in Python (list, tuple, dict,
     set) klar voneinander abgrenzen.
  2. Listen anlegen, Werte per Index austauschen und verstehen, warum Listen
     veränderbar (mutable) sind.
  3. Verschachtelte 2D-Tabellen (Matrizen) und 3D-Listen sicher über mehrere
     Index-Klammern ansprechen und summieren.

Stell dir vor, wir speichern erst eine Einkaufsliste, dann eine 3x3-Tabelle
wie in Excel und schließlich mehrere solcher Tabellen übereinander. Python
bietet dafür vier Grund-Sammlungen:

  ┌───────┬──────────┬──────────┬─────────────┬────────────────────────────┐
  │ Typ   │ Klammern │ Geordnet │ Veränderbar │ Duplikate erlaubt?         │
  ├───────┼──────────┼──────────┼─────────────┼────────────────────────────┤
  │ list  │ [...]    │ Ja       │ Ja (mutable)│ Ja                         │
  │ tuple │ (...)    │ Ja       │ Nein        │ Ja                         │
  │ dict  │ {k: v}   │ Ja (3.7+)│ Ja          │ Schlüssel eindeutig        │
  │ set   │ {...}    │ Nein     │ Ja          │ Nein (automatisch entfernt)│
  └───────┴──────────┴──────────┴─────────────┴────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  mutable    │ Englisch für "veränderbar": Bei Listen dürfen wir einzelne
             │ Einträge jederzeit direkt per liste[index] = neuer_wert ändern.

  immutable  │ Englisch für "unveränderlich": Nach dem Erstellen lassen sich
             │ Elemente nicht mehr direkt überschreiben (z. B. bei tuple, str).

  2D-Liste / │ Eine Liste, deren Elemente wieder eigene Listen (Zeilen) sind.
  Matrix     │ Der Zugriff lautet immer matrix[zeile][spalte].

  list(...)  │ Eingebaute Umwandlungsfunktion: Zerlegt z. B. den String "abcd"
             │ in die vier Einzelzeichen ['a', 'b', 'c', 'd'].
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR STELLEN ALLE VIER SAMMLUNGEN NEBENEINANDER
# ──────────────────────────────────────────────────────────────────────────────
#  Beachte beim Set {1, 1, 2, 2, 3, 3, "4"}: Python entfernt alle doppelten
#  Werte sofort automatisch!

listen = [1, 1.5, "1", True]
tuples = (1, 1.5, "1", True)
dictionaries = {"Name": "Ben Utzer", "Alter": 25}
sets = {1, 1, 2, 2, 3, 3, "4"}
print("Überblick:", listen, tuples, dictionaries, sets)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR ERSTELLEN LISTEN UND ÄNDERN EIN ELEMENT PER INDEX
# ──────────────────────────────────────────────────────────────────────────────
#  Listen können leer starten, aus Strings erzeugt werden oder direkt Rechen-
#  ergebnisse enthalten. Da Listen mutable sind, ersetzen wir Index 1 direkt.

leere_liste = []
buchstaben = list("abcd")
liste_mit_rechnungen = [1, 2, 9 / 3]
print("\nLeere Liste:", leere_liste, "| list('abcd'):", buchstaben, "| Rechnungen:", liste_mit_rechnungen)

liste = [1, 1.5, True, False, "Hallo"]
print("Index 1 vor Änderung:", liste[1])
liste[1] = "Spaß"
print("Liste nach Änderung:", liste)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR ARBEITEN MIT EINER 2D-MATRIX (ZEILEN UND SPALTEN)
# ──────────────────────────────────────────────────────────────────────────────
#  Bei matrix[zeile][spalte] wählt die erste Klammer immer die Zeile und die
#  zweite Klammer die Spalte innerhalb dieser Zeile:
#
#      Spalte:    0   1   2
#      Zeile 0: [ 1,  2,  3 ]
#      Zeile 1: [ 4,  5,  6 ]   ◄── matrix[1][1] = 5
#      Zeile 2: [ 7,  8,  9 ]

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]
print("\nErste Zeile matrix[0]:", matrix[0])
print("Mitte der Matrix matrix[1][1]:", matrix[1][1])

gesamt = 0
for zeile in matrix:
    gesamt += sum(zeile)
print("Gesamtsumme der 3x3-Matrix:", gesamt)


# ──────────────────────────────────────────────────────────────────────────────
#  4 · WIR STEIGEN EINE EBENE TIEFER IN EINE 3D-LISTE
# ──────────────────────────────────────────────────────────────────────────────
#  Pro Dimension kommt einfach ein weiteres Paar eckiger Klammern hinzu:
#  [ebene][zeile][spalte].

liste3d = [
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]],
]
print("\n3D-Ebene 0:", liste3d[0])
print("3D-Ebene 0, Zeile 0:", liste3d[0][0])
print("3D-Einzelwert [0][0][0]:", liste3d[0][0][0])


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Die vier Container-Datentypen:
#     list (geordnet, mutable), tuple (geordnet, immutable), dict (Schlüssel-
#     Wert-Zuordnung, mutable) und set (ungeordnet, ohne Duplikate, mutable).
#
#  2. Mehrdimensionale Listen:
#     Verschachtelte Listen bilden Tabellen (2D) oder Datenwürfel (3D) ab;
#     der Zugriff erfolgt stufenweise von außen nach innen (matrix[zeile][spalte]).
#
#  3. Summieren über Zeilen:
#     Eine for-Schleife über die Zeilen einer 2D-Liste in Kombination mit
#     sum(zeile) berechnet die Gesamtsumme übersichtlich und fehlerfrei.
#
# ══════════════════════════════════════════════════════════════════════════════
