"""
Kapitel 06 – Praxisaufgabe: FizzBuzz-Zahlenfolge von 1 bis 100.

Aufgabe:
Alle Ganzzahlen von 1 bis 100 durchlaufen und nach Teilbarkeit ausgeben:
- Durch 3 und 5 teilbar: „FizzBuzz“
- Nur durch 3 teilbar:   „Fizz“
- Nur durch 5 teilbar:   „Buzz“
- In allen anderen Fällen die Zahl selbst.
"""

# Praxisbeispiel: Wie bei Rabatt- oder Versandregeln im Online-Shop, bei denen mehrere
# Bedingungen gleichzeitig zutreffen können (z. B. "Neukunde UND Bestellwert > 100 €"):
# Die speziellste Kombi-Regel muss immer ZUERST geprüft werden, sonst greift fälschlich
# schon eine der einfacheren Einzelregeln.

# range(1, 101) erzeugt alle Ganzzahlen von 1 bis einschließlich 100 (101 ist exklusiv)
for zahl in range(1, 101):
    # Wichtig: Erst die Kombination (durch 3 UND 5 teilbar) prüfen!
    if zahl % 3 == 0 and zahl % 5 == 0:
        print("FizzBuzz")
    elif zahl % 3 == 0:
        print("Fizz")
    elif zahl % 5 == 0:
        print("Buzz")
    else:
        print(zahl)
