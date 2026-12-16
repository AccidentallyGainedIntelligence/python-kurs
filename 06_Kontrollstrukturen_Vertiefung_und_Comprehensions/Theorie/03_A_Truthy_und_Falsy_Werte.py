"""Kapitel 06 – Theorie 3: Truthy- und Falsy-Werte in Bedingungen."""

# Mischung aus leeren/nullwertigen (falsy) und gefüllten (truthy) Beispielwerten
beispiel_werte = [None, 0, 0.0, "", [], {}, set(), False, 42, "Hallo", [1, 2, 3], True]

# Jeden Wert direkt im if prüfen und per repr() eindeutig darstellen
for wert in beispiel_werte:
    if wert:
        status = "truthy (wahr)"
    else:
        status = "falsy (falsch)"
    print(f"{repr(wert):12} -> {status}")
