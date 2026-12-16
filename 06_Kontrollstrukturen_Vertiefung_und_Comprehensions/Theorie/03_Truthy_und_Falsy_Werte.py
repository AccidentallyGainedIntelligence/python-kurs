"""
Kapitel 06 – Grundlagen: Besondere Bedingungen (Truthy und Falsy).

Kernpunkte:
- Falsy (gelten in if/while automatisch als False): None, 0, 0.0, "", [], {}, set(), False.
- Truthy (gelten in if/while automatisch als True): alle nicht-leeren Sequenzen/Collections
  sowie jede Zahl ungleich 0 und True.
"""

# Praxisbeispiel: Wie bei einem Formular- oder Warenkorb-Check in einer Web-App:
# Statt "if len(warenkorb) > 0:" schreibt man in Python kurz "if warenkorb:",
# um zu prüfen, ob überhaupt Artikel vorhanden sind.

beispiel_werte = [None, 0, 0.0, "", [], {}, set(), False, 42, "Hallo", [1, 2, 3], True]

for wert in beispiel_werte:
    # Python wandelt wert in der if-Bedingung automatisch in True (truthy) oder False (falsy) um
    if wert:
        status = "truthy (wahr)"
    else:
        status = "falsy (falsch)"
    # repr(wert) zeigt Strings mit Anführungszeichen, damit "" gut sichtbar bleibt
    print(f"{repr(wert):12} -> {status}")
