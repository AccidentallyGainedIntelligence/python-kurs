"""
Kapitel 04 – Übung: Einzelnes Element einer Liste gezielt ersetzen.

Aufgabe:
Eine Einkaufsliste mit drei Produkten anlegen, den zweiten Eintrag über seinen
Index durch ein anderes Produkt ersetzen und die geänderte Liste ausgeben.
"""

# Liste mit drei Strings (Zeichenketten) erstellen:
# Index 0 ist "Haferflocken", Index 1 ist "Joghurt", Index 2 ist "Bananen".
einkaufsliste = ["Haferflocken", "Joghurt", "Bananen"]

# Ausgabe der ursprünglichen Liste zum Vergleich.
print("Vorher:", einkaufsliste)

# Listen sind veränderbar (mutable). Über den Index in eckigen Klammern wird ein Element überschrieben.
# Das zweite Element hat den Index 1, weil Python bei 0 anfängt zu zählen.
# Praxisbeispiel: Wenn man in einer Aufgaben-App, einer Lieferbestellung oder im Benutzerprofil einen bestehenden Eintrag bearbeitet, wird genau dieser Eintrag per Index überschrieben.
einkaufsliste[1] = "Quark"

# Ausgabe der Liste nach dem Ersetzen: "Joghurt" wurde durch "Quark" ersetzt.
print("Aktualisierte Einkaufsliste:", einkaufsliste)
