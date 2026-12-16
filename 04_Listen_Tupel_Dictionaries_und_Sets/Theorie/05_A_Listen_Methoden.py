"""Kapitel 04 · Theorie 5: Wichtige Listen-Methoden (Hinzufügen, Suchen, Entfernen, Sortieren)."""

liste = [1, 1.5, True, False, "Hallo"]
print("Startliste:", liste)

# Hinzufügen: append() hinten, insert() an gewünschtem Index
liste.append(1)
print("Nach append(1):", liste)

liste.insert(1, 3)
print("Nach insert(1, 3):", liste)

# Länge, Häufigkeit (count) und erste Fundstelle (index)
print("\nLänge len(liste):", len(liste))
print("Letztes Element via len - 1:", liste[len(liste) - 1])
print("Wie oft kommt 1 vor? count(1):", liste.count(1))
print("Erster Index von 1.5:", liste.index(1.5))

# Entfernen: remove() nach Wert, pop() nach Position mit Rückgabewert
liste.remove(1)
print("\nNach remove(1):", liste)

letztes = liste.pop()
print("pop() entfernte:", letztes, "| Liste:", liste)

an_index_2 = liste.pop(2)
print("pop(2) entfernte:", an_index_2, "| Liste:", liste)

# Sortieren: sorted() erzeugt neue Liste, .sort() sortiert direkt in-place
zahlen = [9, 0, -1, 7, 1, 2, 5, 3, 54, 12, 17]
neu_sortiert = sorted(zahlen)
print("\nOriginal nach sorted():", zahlen)
print("Neue sortierte Liste:  ", neu_sortiert)

zahlen.sort()
print("Original nach .sort(): ", zahlen)

woerter = ["c", "b", "a"]
woerter.sort()
print("Alphabetisch sortiert: ", woerter)
