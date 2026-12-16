"""Kapitel 06 – Praxis 5: Interaktive Aufgabenliste bis zum Abbruchwort."""

aufgaben = []

print("Gib deine Aufgaben nacheinander ein (tippe 'Fertig' zum Beenden):")

# Aufgaben sammeln, bis das Schlüsselwort 'Fertig' eingegeben wird
while True:
    eintrag = input("Neue Aufgabe: ").strip()

    if eintrag.lower() == "fertig":
        break

    if not eintrag:
        print("Leere Eingabe übersprungen.")
        continue

    aufgaben.append(eintrag)

# Gesammelte Aufgaben nummeriert ab 1 ausgeben
print("\nDeine Aufgabenliste:")
if aufgaben:
    for nummer, aufgabe in enumerate(aufgaben, start=1):
        print(f"{nummer}. {aufgabe}")
else:
    print("Keine Aufgaben eingetragen.")
