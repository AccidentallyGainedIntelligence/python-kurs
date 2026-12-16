"""Kapitel 05 – Theorie 1: Verzweigungen mit if, elif und else."""

# 1. Einfache if / elif / else-Verzweigung anhand der Temperatur
temperatur = 18

if temperatur >= 25:
    print("Es ist warm – T-Shirt reicht.")
elif temperatur >= 15:
    print("Angenehm – eine leichte Jacke ist gut.")
else:
    print("Es ist kühl – warm anziehen.")

# 2. Mehrere Bedingungen mit and und not verknüpfen
alter = 20
hat_ticket = True

if alter >= 18 and hat_ticket:
    print("\nEintritt erlaubt.")
elif not hat_ticket:
    print("\nBitte zuerst ein Ticket kaufen.")
else:
    print("\nEintritt erst ab 18 Jahren.")

# 3. Zugehörigkeit in einer Liste mit 'in' prüfen
erlaubte_rollen = ["Admin", "Dozent", "Support"]
rolle = "Dozent"

if rolle in erlaubte_rollen:
    print(f"Rolle '{rolle}' hat Zugriff.")
else:
    print(f"Rolle '{rolle}' hat keinen Zugriff.")
