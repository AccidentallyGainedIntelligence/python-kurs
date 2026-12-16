"""Kapitel 04 · Übung 3: Einzelnes Element einer Liste gezielt per Index ersetzen."""

# Einkaufsliste mit drei Einträgen (Indizes 0, 1, 2)
einkaufsliste = ["Haferflocken", "Joghurt", "Bananen"]
print("Vorher:", einkaufsliste)

# Zweites Element (Index 1) direkt überschreiben, da Listen veränderbar sind
einkaufsliste[1] = "Quark"
print("Aktualisierte Einkaufsliste:", einkaufsliste)
