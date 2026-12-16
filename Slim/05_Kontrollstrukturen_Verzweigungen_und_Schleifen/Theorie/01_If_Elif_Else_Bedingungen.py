"""Kapitel 05 – Grundlagen: Verzweigungen mit if, elif und else. (Slim)."""


temperatur = 18

if temperatur >= 25:
    print("Es ist warm – T-Shirt reicht.")
elif temperatur >= 15:
    print("Angenehm – eine leichte Jacke ist gut.")
else:
    print("Es ist kühl – warm anziehen.")

alter = 20
hat_ticket = True

if alter >= 18 and hat_ticket:
    print("\nEintritt erlaubt.")
elif not hat_ticket:
    print("\nBitte zuerst ein Ticket kaufen.")
else:
    print("\nEintritt erst ab 18 Jahren.")

erlaubte_rollen = ["Admin", "Dozent", "Support"]
rolle = "Dozent"

if rolle in erlaubte_rollen:
    print(f"Rolle '{rolle}' hat Zugriff.")
else:
    print(f"Rolle '{rolle}' hat keinen Zugriff.")
