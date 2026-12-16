"""
Kapitel 04 – Grundlagen: Sets (Mengen ohne Duplikate) und Frozensets.

- Set {...}: Ungeordnete, nicht-indexierte, veränderbare Sammlung OHNE Duplikate.
  Reihenfolge ist nicht garantiert; kein Zugriff per Index (mein_set[0] -> Fehler).
- Achtung: {} erzeugt ein leeres Dictionary, KEIN Set! Ein leeres Set entsteht mit set().
- Frozenset: Unveränderliche Variante eines Sets (kein .add() / .remove()).
"""

# 1. Set erstellen (Duplikate verschwinden automatisch)
mein_set = {1, 1.5, 2, "a", 1, 2}
print("Set ohne Duplikate:", mein_set)

# Elemente hinzufügen und entfernen
mein_set.add(21)
mein_set.remove(2)
print("Nach add(21) und remove(2):", mein_set)

# Achtung bei leeren geschweiften Klammern:
print("\nTyp von {}:", type({}))       # dict!
print("Typ von set():", type(set()))   # set!

# 2. Praxis-Trick: Duplikate schnell aus einer Liste entfernen
mit_duplikaten = [1, 2, 2, 3, 4, 5, 5, 6, 7, 8, 9, 0, 5, 4, 3, 2, 1]
ohne_duplikate = list(set(mit_duplikaten))
print("\nListe ohne Duplikate (Reihenfolge kann sich ändern):", ohne_duplikate)

# 3. Mengenoperationen (wie in der Mathematik)
a = {1, 2, 3}
b = {2, 3, 4}
print("\nVereinigung (union):               ", a.union(b))                 # {1, 2, 3, 4}
print("Schnittmenge (intersection):       ", a.intersection(b))          # {2, 3}
print("Differenz (nur in a):              ", a.difference(b))            # {1}
print("Symmetrische Differenz (nur in 1): ", a.symmetric_difference(b))  # {1, 4}

# 4. Frozenset (unveränderliches Set)
mein_frozen = frozenset({1, 2, 3})
print("\nFrozenset:", mein_frozen, "| Typ:", type(mein_frozen))
# mein_frozen.add(4)  # AttributeError: Frozensets sind unveränderbar!
