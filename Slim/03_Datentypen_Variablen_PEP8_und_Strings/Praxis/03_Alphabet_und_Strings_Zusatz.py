"""Kapitel 03 – Praxisaufgabe: Zeichenketten, Indizes und String-Methoden. (Slim)."""


alphabet = "abcdefghijklmnopqrstuvwxyz"
print("Erster Buchstabe groß:", alphabet[0].upper())
print("Letzter Buchstabe groß:", alphabet[-1].upper())

beispiel = "Python lernen"
print("\nGroß + !!!:", beispiel.upper() + "!!!")

satz = "Ein kurzer Satz mit Leerzeichen"
print("Mit Bindestrichen:", satz.replace(" ", "-"))

vorname = "Lukas"
nachname = "Berger"
initialen = f"{vorname[0].upper()}.{nachname[0].upper()}."
print("Initialen:", initialen)

satz_vokale = "Morgen startet ein neues Projekt"
ersetzt = satz_vokale
for vokal in "aeiouäöüAEIOUÄÖÜ":
    ersetzt = ersetzt.replace(vokal, "*")
print("Ohne Vokale:", ersetzt)

symbol = "★"
print("Symbol 8x:", symbol * 8)
