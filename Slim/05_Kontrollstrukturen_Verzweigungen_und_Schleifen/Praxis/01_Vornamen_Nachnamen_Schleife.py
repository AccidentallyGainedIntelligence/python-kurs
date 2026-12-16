"""Kapitel 05 – Praxisaufgabe: Vor- und Nachnamen über ihren Listen-Index kombinieren. (Slim)."""


vorname_liste = ["Hannah", "Jonas", "Miriam", "Lukas"]
nachname_liste = ["Weber", "Keller", "Hofmann", "Bauer"]

for index in range(len(vorname_liste)):
    print(f"{vorname_liste[index]} {nachname_liste[index]}")

zaehler = 0
while zaehler < len(vorname_liste):
    print(vorname_liste[zaehler], nachname_liste[zaehler])
    zaehler += 1

print()
