"""
Kapitel 02 – Praxisaufgabe: Variablentausch und letzte Ziffer einer Ganzzahl.

Aufgabe:
- Zwei Ganzzahl-Variablen (hier a = 9 und b = 23) anlegen und ihre Inhalte
  ohne Hilfsvariable gegeneinander tauschen.
- Aus einer mehrstelligen Ganzzahl (hier c = 4827) allein die Einerstelle
  (letzte Ziffer) berechnen und ausgeben.
"""

# Teil 1: Direkter Tausch zweier Variablen ohne Hilfsvariable
# Praxisbeispiel: Werte direkt gegeneinander zu tauschen ist die Grundlage von Sortierverfahren,
# z. B. beim Sortieren von Preisen im Online-Shop oder beim Tauschen zweier Plätze in einer Rangliste.
# Zwei Variablen anlegen: a erhält die Ganzzahl (int) 9, b erhält die Ganzzahl (int) 23.
a = 9
b = 23
# Der f-String (f"...") setzt die aktuellen Werte von {a} und {b} direkt in den Text ein.
print(f"Vorher:  a = {a}, b = {b}")

# Mehrfachzuweisung in einer Zeile: Python liest zuerst rechts beide Werte (b ist 23, a ist 9)
# und weist sie danach gleichzeitig den Variablen links zu (a wird 23, b wird 9).
a, b = b, a  # Beide Werte gleichzeitig über Kreuz zuweisen
print(f"Nachher: a = {a}, b = {b}")

# Teil 2: Letzte Ziffer mit Modulo 10 (% 10) bestimmen
# Praxisbeispiel: Mit % 10 isolieren Programme einzelne Prüfziffern, etwa beim Validieren von
# EAN-Strichcodes an der Supermarktkasse, IBAN-Kontonummern oder Artikelnummern.
# Variable c erhält die Ganzzahl (int) 4827.
c = 4827
# Der Modulo-Operator (%) liefert den Divisionsrest.
# Beim Teilen durch 10 ist der Rest immer genau die letzte Ziffer (4827 = 482 * 10 + 7, Rest ist 7).
letzte_ziffer = c % 10
# Ergebnis mit einem f-String ausgeben.
print(f"Letzte Ziffer von {c}: {letzte_ziffer}")
