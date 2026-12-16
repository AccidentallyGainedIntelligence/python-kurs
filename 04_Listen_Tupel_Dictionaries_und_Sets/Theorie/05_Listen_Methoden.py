"""
Kapitel 04 – Grundlagen: Wichtige Listen-Methoden und Sortieren.

- Hinzufügen: .append(wert) hängt hinten an, .insert(index, wert) fügt an Position ein.
- Prüfen:     len(liste), .count(wert), .index(wert).
- Entfernen:  .remove(wert) löscht ersten Treffer; .pop() / .pop(index) löscht per Position
              und gibt das entfernte Element zurück.
- Sortieren:  liste.sort() verändert die Liste direkt (in-place);
              sorted(liste) lässt das Original unangetastet und liefert eine neue Liste.
"""

liste = [1, 1.5, True, False, "Hallo"]
print("Startliste:", liste)

# 1. Hinzufügen
liste.append(1)
print("Nach append(1):", liste)

liste.insert(1, 3)  # Wert 3 an Index 1 einfügen
print("Nach insert(1, 3):", liste)

# 2. Länge, Zählen und Suchen
print("\nLänge len(liste):", len(liste))
print("Letztes Element via len - 1:", liste[len(liste) - 1])
print("Wie oft kommt 1 vor? count(1):", liste.count(1))  # Hinweis: True zählt in Python wie 1!
print("Erster Index von 1.5:", liste.index(1.5))

# 3. Entfernen
liste.remove(1)  # entfernt nur das erste Vorkommen von 1
print("\nNach remove(1):", liste)

letztes = liste.pop()  # Standard: letztes Element (Index -1)
print("pop() entfernte:", letztes, "| Liste:", liste)

an_index_2 = liste.pop(2)
print("pop(2) entfernte:", an_index_2, "| Liste:", liste)

# 4. Sortieren: sort() vs. sorted()
zahlen = [9, 0, -1, 7, 1, 2, 5, 3, 54, 12, 17]
neu_sortiert = sorted(zahlen)  # Original bleibt unverändert
print("\nOriginal nach sorted():", zahlen)
print("Neue sortierte Liste:  ", neu_sortiert)

zahlen.sort()  # verändert 'zahlen' direkt!
print("Original nach .sort(): ", zahlen)

woerter = ["c", "b", "a"]
woerter.sort()
print("Alphabetisch sortiert: ", woerter)
# Wichtig: Zahlen und Strings nicht in derselben Liste mischen beim Sortieren!
