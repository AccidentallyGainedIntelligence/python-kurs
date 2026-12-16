"""
Kapitel 06 – Praxisaufgabe: Interaktive Aufgabenliste bis zum Abbruchwort.

Aufgabe:
Einträge über eine Eingabeschleife sammeln und in einer Liste ablegen, bis
das Schlüsselwort „Fertig“ eingegeben wird. Danach alle gespeicherten Punkte
nummeriert ausgeben.
"""

# Praxisbeispiel: Wie in einer To-Do-App (z. B. Apple Erinnerungen oder Microsoft To Do)
# oder beim Einscannen von Artikeln an einer Kasse: Neue Einträge werden so lange
# an eine Liste angehängt, bis ein fester Stopp-Befehl ("Fertig") eingegeben wird.

aufgaben = []  # Leere Liste für alle eingegebenen Aufgaben

print("Gib deine Aufgaben nacheinander ein (tippe 'Fertig' zum Beenden):")

while True:
    eintrag = input("Neue Aufgabe: ").strip()

    # Groß-/Kleinschreibung mit .lower() vereinheitlichen, damit auch "fertig" klappt
    if eintrag.lower() == "fertig":
        break

    # Leere Eingaben (nur Enter gedrückt) dank truthy/falsy-Prüfung nicht speichern
    if not eintrag:
        print("Leere Eingabe übersprungen.")
        continue

    # Gültige Aufgabe ans Ende der Liste anhängen
    aufgaben.append(eintrag)

print("\nDeine Aufgabenliste:")
if aufgaben:
    # enumerate(..., start=1) nummeriert die Aufgaben automatisch ab 1
    for nummer, aufgabe in enumerate(aufgaben, start=1):
        print(f"{nummer}. {aufgabe}")
else:
    print("Keine Aufgaben eingetragen.")
