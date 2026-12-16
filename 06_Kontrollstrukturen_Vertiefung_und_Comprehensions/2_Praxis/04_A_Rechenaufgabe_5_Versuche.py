"""Kapitel 06 – Praxis 4: Kopfrechenaufgabe mit begrenzter Versuchsanzahl."""

zahl_1 = 9
zahl_2 = 6
richtiges_ergebnis = zahl_1 * zahl_2
max_versuche = 5

print(f"Löse die Aufgabe: Was ergibt {zahl_1} * {zahl_2}?")

# Feste Anzahl Versuche mit for-Schleife und Schleifen-else für den Verlustfall
for versuch in range(1, max_versuche + 1):
    eingabe = input(f"Versuch {versuch}/{max_versuche} – deine Antwort: ").strip()

    try:
        antwort = int(eingabe)
    except ValueError:
        print("Ungültige Eingabe (keine ganze Zahl) – dieser Versuch zählt als Fehler.")
        continue

    if antwort == richtiges_ergebnis:
        print(f"Super! {richtiges_ergebnis} ist richtig – gewonnen in Versuch {versuch}!")
        break
    else:
        verbleibend = max_versuche - versuch
        if verbleibend > 0:
            print(f"Leider falsch. Du hast noch {verbleibend} Versuch(e).")
else:
    print(f"Alle {max_versuche} Versuche aufgebraucht – du hast verloren! Lösung war {richtiges_ergebnis}.")
