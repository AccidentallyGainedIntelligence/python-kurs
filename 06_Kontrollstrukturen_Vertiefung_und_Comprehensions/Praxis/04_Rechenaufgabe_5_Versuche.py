"""
Kapitel 06 – Praxisaufgabe: Kopfrechenaufgabe mit begrenzter Versuchsanzahl.

Aufgabe:
Eine einfache Multiplikationsaufgabe auf der Konsole stellen und bis zu fünf
Lösungsversuche zulassen. Bei richtiger Antwort sofort gratulieren; sind alle
Versuche verbraucht, eine passende Abschlussmeldung mit der Lösung ausgeben.
"""

# Praxisbeispiel: Wie eine PIN-Eingabe beim Online-Banking oder Smartphone-Sperrbildschirm:
# Der Nutzer hat eine feste Anzahl an Versuchen (hier 5); ist das Limit erreicht,
# bricht der Vorgang mit einer Sperr- bzw. Verlustmeldung ab.

zahl_1 = 9
zahl_2 = 6
richtiges_ergebnis = zahl_1 * zahl_2
max_versuche = 5

print(f"Löse die Aufgabe: Was ergibt {zahl_1} * {zahl_2}?")

# for-Schleife zählt die Versuche von 1 bis einschließlich 5
for versuch in range(1, max_versuche + 1):
    eingabe = input(f"Versuch {versuch}/{max_versuche} – deine Antwort: ").strip()

    # Schutz gegen Absturz bei Texteingaben
    try:
        antwort = int(eingabe)
    except ValueError:
        print("Ungültige Eingabe (keine ganze Zahl) – dieser Versuch zählt als Fehler.")
        continue

    if antwort == richtiges_ergebnis:
        print(f"Super! {richtiges_ergebnis} ist richtig – gewonnen in Versuch {versuch}!")
        break  # Korrekt gelöst -> Schleife vorzeitig beenden (else-Zweig wird übersprungen)
    else:
        verbleibend = max_versuche - versuch
        if verbleibend > 0:
            print(f"Leider falsch. Du hast noch {verbleibend} Versuch(e).")
else:
    # Der else-Zweig einer for-Schleife läuft nur, wenn kein break ausgelöst wurde
    print(f"Alle {max_versuche} Versuche aufgebraucht – du hast verloren! Lösung war {richtiges_ergebnis}.")
