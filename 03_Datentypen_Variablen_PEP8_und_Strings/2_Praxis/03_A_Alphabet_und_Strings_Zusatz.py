"""Kapitel 03 · Praxis 3: Zeichenketten, Indizes, Initialen und String-Methoden."""

# Erster ([0]) und letzter ([-1]) Buchstabe in Großbuchstaben
alphabet = "abcdefghijklmnopqrstuvwxyz"
print("Erster Buchstabe groß:", alphabet[0].upper())
print("Letzter Buchstabe groß:", alphabet[-1].upper())

# Großbuchstaben mit Textverkettung (+)
beispiel = "Python lernen"
print("\nGroß + !!!:", beispiel.upper() + "!!!")

# Leerzeichen durch Bindestriche ersetzen
satz = "Ein kurzer Satz mit Leerzeichen"
print("Mit Bindestrichen:", satz.replace(" ", "-"))

# Initialen aus Vor- und Nachname bilden
vorname = "Lukas"
nachname = "Berger"
initialen = f"{vorname[0].upper()}.{nachname[0].upper()}."
print("Initialen:", initialen)

# Alle Vokale schrittweise durch * ersetzen
satz_vokale = "Morgen startet ein neues Projekt"
ersetzt = satz_vokale
for vokal in "aeiouäöüAEIOUÄÖÜ":
    ersetzt = ersetzt.replace(vokal, "*")
print("Ohne Vokale:", ersetzt)

# Zeichenkette 8-mal mit * wiederholen
symbol = "★"
print("Symbol 8x:", symbol * 8)
