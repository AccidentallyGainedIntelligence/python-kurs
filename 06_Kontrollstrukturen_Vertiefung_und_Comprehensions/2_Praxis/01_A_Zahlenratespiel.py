"""Kapitel 06 – Praxis 1: Zahlenratespiel mit Eingabeprüfung per try/except."""

geheimzahl = 638
versuche = 0

print("Errate die gesuchte dreistellige Zahl (100 bis 999)!")

# Endlosschleife bis zum Treffer; Texteingaben werden per try/except abgefangen
while True:
    eingabe = input("Deine Zahl: ").strip()

    try:
        geratene_zahl = int(eingabe)
    except ValueError:
        print("Ungültige Eingabe! Bitte gib eine ganze Zahl ein (keinen Text).")
        continue

    versuche += 1

    # Tipp mit Geheimzahl vergleichen und Richtungs-Hinweis geben
    if geratene_zahl == geheimzahl:
        print(f"Richtig! Du hast die Zahl {geheimzahl} in {versuche} Versuchen erraten.")
        break
    elif geratene_zahl < geheimzahl:
        print("Falsch – die gesuchte Zahl ist GRÖSSER.")
    else:
        print("Falsch – die gesuchte Zahl ist KLEINER.")
