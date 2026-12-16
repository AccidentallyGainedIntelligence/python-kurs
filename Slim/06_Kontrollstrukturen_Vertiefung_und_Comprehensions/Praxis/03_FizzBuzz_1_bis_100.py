"""Kapitel 06 – Praxisaufgabe: FizzBuzz-Zahlenfolge von 1 bis 100. (Slim)."""


for zahl in range(1, 101):
    if zahl % 3 == 0 and zahl % 5 == 0:
        print("FizzBuzz")
    elif zahl % 3 == 0:
        print("Fizz")
    elif zahl % 5 == 0:
        print("Buzz")
    else:
        print(zahl)
