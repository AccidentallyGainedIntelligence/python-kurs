"""Kapitel 04 · Übung 5: Teilliste [1:4] per Slicing ausschneiden."""

# Liste mit sechs Zahlen (Indizes 0 bis 5)
zahlen = [5, 15, 25, 35, 45, 55]

# Slicing [1:4]: Startindex 1 inklusive, Stoppindex 4 exklusive -> Indizes 1, 2, 3
mittlere_drei = zahlen[1:4]

print("Gesamte Liste:", zahlen)
print("Mittlere drei Elemente [1:4]:", mittlere_drei)
