"""Kapitel 05 – Praxisaufgabe: Caesar-Verschlüsselung und -Entschlüsselung. (Slim)."""


text = input("Text eingeben: ")
verschiebung = int(input("Verschiebewert (z. B. 4): "))
modus = input("Verschlüsseln (v) oder Entschlüsseln (e)? ").strip().lower()

if modus == "e":
    verschiebung = -verschiebung

ergebnis = ""
for zeichen in text:
    if "A" <= zeichen <= "Z":
        neu = (ord(zeichen) - ord("A") + verschiebung) % 26 + ord("A")
        ergebnis += chr(neu)
    elif "a" <= zeichen <= "z":
        neu = (ord(zeichen) - ord("a") + verschiebung) % 26 + ord("a")
        ergebnis += chr(neu)
    else:
        ergebnis += zeichen

print("Ergebnis:", ergebnis)

kleinbuchstaben = "abcdefghijklmnopqrstuvwxyz"
grossbuchstaben = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ergebnis_alt = ""

for zeichen in text:
    if zeichen in kleinbuchstaben:
        index = kleinbuchstaben.index(zeichen)
        neuer_index = (index + verschiebung) % 26
        ergebnis_alt += kleinbuchstaben[neuer_index]
    elif zeichen in grossbuchstaben:
        index = grossbuchstaben.index(zeichen)
        neuer_index = (index + verschiebung) % 26
        ergebnis_alt += grossbuchstaben[neuer_index]
    else:
        ergebnis_alt += zeichen

print("Ergebnis (Alternative):", ergebnis_alt)
