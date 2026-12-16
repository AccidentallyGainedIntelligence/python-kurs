"""Kapitel 04 – Grundlagen: Sets (Mengen ohne Duplikate) und Frozensets. (Slim)."""


mein_set = {1, 1.5, 2, "a", 1, 2}
print("Set ohne Duplikate:", mein_set)

mein_set.add(21)
mein_set.remove(2)
print("Nach add(21) und remove(2):", mein_set)

print("\nTyp von {}:", type({}))
print("Typ von set():", type(set()))

mit_duplikaten = [1, 2, 2, 3, 4, 5, 5, 6, 7, 8, 9, 0, 5, 4, 3, 2, 1]
ohne_duplikate = list(set(mit_duplikaten))
print("\nListe ohne Duplikate (Reihenfolge kann sich ändern):", ohne_duplikate)

a = {1, 2, 3}
b = {2, 3, 4}
print("\nVereinigung (union):               ", a.union(b))
print("Schnittmenge (intersection):       ", a.intersection(b))
print("Differenz (nur in a):              ", a.difference(b))
print("Symmetrische Differenz (nur in 1): ", a.symmetric_difference(b))

mein_frozen = frozenset({1, 2, 3})
print("\nFrozenset:", mein_frozen, "| Typ:", type(mein_frozen))
