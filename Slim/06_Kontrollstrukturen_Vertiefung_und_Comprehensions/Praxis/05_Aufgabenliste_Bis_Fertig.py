"""Kapitel 06 – Praxisaufgabe: Interaktive Aufgabenliste bis zum Abbruchwort. (Slim)."""


aufgaben = []

print("Gib deine Aufgaben nacheinander ein (tippe 'Fertig' zum Beenden):")

while True:
    eintrag = input("Neue Aufgabe: ").strip()

    if eintrag.lower() == "fertig":
        break

    if not eintrag:
        print("Leere Eingabe übersprungen.")
        continue

    aufgaben.append(eintrag)

print("\nDeine Aufgabenliste:")
if aufgaben:
    for nummer, aufgabe in enumerate(aufgaben, start=1):
        print(f"{nummer}. {aufgabe}")
else:
    print("Keine Aufgaben eingetragen.")
