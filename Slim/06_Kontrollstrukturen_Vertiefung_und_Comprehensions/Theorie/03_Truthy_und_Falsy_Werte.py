"""Kapitel 06 – Grundlagen: Besondere Bedingungen (Truthy und Falsy). (Slim)."""


beispiel_werte = [None, 0, 0.0, "", [], {}, set(), False, 42, "Hallo", [1, 2, 3], True]

for wert in beispiel_werte:
    if wert:
        status = "truthy (wahr)"
    else:
        status = "falsy (falsch)"
    print(f"{repr(wert):12} -> {status}")
