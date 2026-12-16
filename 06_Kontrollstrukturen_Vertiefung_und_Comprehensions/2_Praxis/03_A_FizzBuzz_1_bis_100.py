"""Kapitel 06 – Praxis 3: FizzBuzz-Zahlenfolge von 1 bis 100."""

# Alle Zahlen von 1 bis einschließlich 100 durchlaufen
for zahl in range(1, 101):
    # Speziellste Kombi-Bedingung (3 und 5) zwingend zuerst prüfen
    if zahl % 3 == 0 and zahl % 5 == 0:
        print("FizzBuzz")
    elif zahl % 3 == 0:
        print("Fizz")
    elif zahl % 5 == 0:
        print("Buzz")
    else:
        print(zahl)
