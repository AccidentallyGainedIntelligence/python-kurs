"""
Kapitel 06 – Vertiefung: Zahlenbereich mit Ausschlussregeln (continue).

Aufgabe:
Alle Zahlen von 1 bis 60 durchlaufen und ausgeben, dabei jedoch folgende
Werte mithilfe von continue überspringen:
- alle Vielfachen von 4
- alle Zahlen, in deren Zifferndarstellung die Ziffer 7 vorkommt
"""

# Praxisbeispiel: Wie beim Filtern von Produkt- oder Datensatzlisten in einer Verwaltung:
# Einträge, die bestimmte Ausschlussregeln treffen (z. B. gesperrte Nummern oder
# Wartungsintervalle), werden mit continue übersprungen, während der Rest ausgegeben wird.

print("Zahlen von 1 bis 60 (ohne Vielfache von 4 und ohne Ziffer 7):")
for zahl in range(1, 61):
    # "7" in str(zahl) wandelt die Zahl kurz in Text um und prüft, ob die Ziffer '7' vorkommt
    if zahl % 4 == 0 or "7" in str(zahl):
        continue  # Aktuelle Zahl überspringen und direkt zur nächsten gehen
    print(zahl)
