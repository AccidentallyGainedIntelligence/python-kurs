"""
Kapitel 04 – Übung: Teilliste per Slicing ausschneiden.

Aufgabe:
Eine Liste mit sechs Zahlen (5, 15, 25, 35, 45, 55) erstellen und mithilfe
von Slicing die drei Elemente an den Indizes 1 bis 3 ([15, 25, 35]) ausgeben.
"""

# Liste mit sechs Zahlen:
# Index 0=5, Index 1=15, Index 2=25, Index 3=35, Index 4=45, Index 5=55.
zahlen = [5, 15, 25, 35, 45, 55]

# Slicing mit [start:stop] erzeugt eine neue Teilliste aus einem Teilbereich.
# start (hier 1) ist inklusive, also ist Index 1 (Wert 15) dabei.
# stop (hier 4) ist exklusive, also wird vor Index 4 (Wert 45) gestoppt.
# Dadurch enthält mittlere_drei die Elemente an Index 1, 2 und 3: [15, 25, 35].
# Praxisbeispiel: Beim Seitenblättern (Pagination) in einem Online-Shop oder bei Suchergebnissen schneidet Slicing genau die Einträge für die aktuelle Seite (z. B. Treffer 10 bis 20) aus der Gesamtliste aus.
mittlere_drei = zahlen[1:4]

# Die ursprüngliche Liste "zahlen" bleibt unverändert; nur die neue Teilliste enthält den Ausschnitt.
print("Gesamte Liste:", zahlen)
print("Mittlere drei Elemente [1:4]:", mittlere_drei)
