"""Kapitel 06 – Praxisaufgabe: Zahlenratespiel mit Eingabeprüfung. (Slim)."""


geheimzahl = 638
versuche = 0

print("Errate die gesuchte dreistellige Zahl (100 bis 999)!")

while True:
    eingabe = input("Deine Zahl: ").strip()

    try:
        geratene_zahl = int(eingabe)
    except ValueError:
        print("Ungültige Eingabe! Bitte gib eine ganze Zahl ein (keinen Text).")
        continue

    versuche += 1

    if geratene_zahl == geheimzahl:
        print(f"Richtig! Du hast die Zahl {geheimzahl} in {versuche} Versuchen erraten.")
        break
    elif geratene_zahl < geheimzahl:
        print("Falsch – die gesuchte Zahl ist GRÖSSER.")
    else:
        print("Falsch – die gesuchte Zahl ist KLEINER.")
