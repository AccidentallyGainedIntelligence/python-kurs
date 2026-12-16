"""
Kapitel 04 – Übung: Listenelemente anfügen und entfernen.

Aufgabe:
Mit einer Liste aus zwei Städten starten, eine dritte Stadt per append()
anhängen, danach den ersten Eintrag mit pop(0) entnehmen und das Ergebnis
ausgeben.
"""

# Startliste mit zwei Städten als Strings (Index 0 ist "Hamburg", Index 1 ist "Köln").
staedte = ["Hamburg", "Köln"]
print("Startliste:", staedte)

# .append("Leipzig") hängt das neue Element ganz hinten an die Liste an.
# Danach enthält die Liste ["Hamburg", "Köln", "Leipzig"].
# Praxisbeispiel: In einer Drucker-Warteschlange oder einer Support-Ticketliste werden neue Aufträge mit append() hinten eingereiht.
staedte.append("Leipzig")

# .pop(0) entfernt das Element am Index 0 (das erste Element, also "Hamburg")
# und gibt den entfernten Wert zurück. Dieser Wert wird in der Variable "entfernt" gespeichert.
# Praxisbeispiel: In einer Warteschlange (First-In-First-Out) holt pop(0) den ältesten Druckauftrag oder das nächste Support-Ticket vorn aus der Liste zur Bearbeitung.
entfernt = staedte.pop(0)

# Gibt zuerst das entfernte Element und danach die verbleibende Liste aus.
print("Entfernte Stadt:", entfernt)
print("Veränderte Liste:", staedte)
