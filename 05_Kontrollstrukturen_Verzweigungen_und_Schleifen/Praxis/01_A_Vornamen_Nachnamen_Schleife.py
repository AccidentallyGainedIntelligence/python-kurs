"""Kapitel 05 – Praxis 1: Vor- und Nachnamen über ihren Listen-Index kombinieren."""

# Zwei gleich lange Listen: Jede Indexposition gehört paarweise zusammen
vorname_liste = ["Hannah", "Jonas", "Miriam", "Lukas"]
nachname_liste = ["Weber", "Keller", "Hofmann", "Bauer"]

# Lösung 1: for-Schleife mit range(len(...))
for index in range(len(vorname_liste)):
    print(f"{vorname_liste[index]} {nachname_liste[index]}")

# Lösung 2: Alternative mit kopfgesteuerter while-Schleife
zaehler = 0
while zaehler < len(vorname_liste):
    print(vorname_liste[zaehler], nachname_liste[zaehler])
    zaehler += 1

print()
