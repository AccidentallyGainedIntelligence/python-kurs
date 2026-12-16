"""
Kapitel 06 – Praxisaufgabe: Zahlenratespiel mit Eingabeprüfung.

Aufgabe:
Eine feste dreistellige Zielzahl hinterlegen und per Schleife solange Tipps
einlesen, bis sie erraten wurde. Ungültige Texteingaben sollen per try/except
ohne Absturz abgefangen werden; bei falschen Zahlen gibt das Programm an, ob
die gesuchte Zahl größer oder kleiner ist.
"""

# Praxisbeispiel: Wie die Eingabeprüfung in einem Web-Formular oder Geldautomaten:
# Tippt jemand Buchstaben statt Ziffern ein, fängt try/except den Fehler sauber ab,
# statt dass die Anwendung mit einer Fehlermeldung abstürzt.

geheimzahl = 638  # Beliebige dreistellige Zahl (100 bis 999)
versuche = 0      # Zählt mit, wie viele gültige Rateversuche benötigt wurden

print("Errate die gesuchte dreistellige Zahl (100 bis 999)!")

# Endlosschleife läuft so lange, bis die Zahl erraten und break erreicht wird
while True:
    eingabe = input("Deine Zahl: ").strip()

    # try/except schützt das Programm vor einem Absturz (ValueError),
    # falls der Text nicht in eine Ganzzahl umgewandelt werden kann (z. B. "Hallo")
    try:
        geratene_zahl = int(eingabe)
    except ValueError:
        print("Ungültige Eingabe! Bitte gib eine ganze Zahl ein (keinen Text).")
        continue  # Rest des Durchlaufs überspringen und sofort neu fragen

    versuche += 1

    # Vergleich der geratenen Zahl mit der Geheimzahl
    if geratene_zahl == geheimzahl:
        print(f"Richtig! Du hast die Zahl {geheimzahl} in {versuche} Versuchen erraten.")
        break  # Spiel gewonnen -> Schleife beenden
    elif geratene_zahl < geheimzahl:
        print("Falsch – die gesuchte Zahl ist GRÖSSER.")
    else:
        print("Falsch – die gesuchte Zahl ist KLEINER.")
