"""
Kapitel 05 – Grundlagen: Verzweigungen mit if, elif und else.

Kontrollstrukturen steuern, welcher Code wann ausgeführt wird:
- if bedingung:   wird ausgeführt, wenn die Bedingung True (wahr) ist
- elif bedingung: weitere Prüfung, falls die vorherige Bedingung False (falsch) war
- else:           Auffangzweig, wenn keine der Bedingungen darüber zutraf

Wichtig:
- Nach if / elif / else steht immer ein Doppelpunkt (:).
- Der zugehörige Block muss eingerückt sein (Standard: 4 Leerzeichen).
- Mehrere Bedingungen lassen sich mit and (und), or (oder) und not (nicht) verknüpfen.
"""

# 1. Einfache if / elif / else-Verzweigung
temperatur = 18

if temperatur >= 25:
    print("Es ist warm – T-Shirt reicht.")
elif temperatur >= 15:
    print("Angenehm – eine leichte Jacke ist gut.")
else:
    print("Es ist kühl – warm anziehen.")

# 2. Logische Operatoren: and, or, not
alter = 20
hat_ticket = True

if alter >= 18 and hat_ticket:
    print("\nEintritt erlaubt.")
elif not hat_ticket:
    print("\nBitte zuerst ein Ticket kaufen.")
else:
    print("\nEintritt erst ab 18 Jahren.")

# 3. Zugehörigkeit prüfen mit 'in'
erlaubte_rollen = ["Admin", "Dozent", "Support"]
rolle = "Dozent"

if rolle in erlaubte_rollen:
    print(f"Rolle '{rolle}' hat Zugriff.")
else:
    print(f"Rolle '{rolle}' hat keinen Zugriff.")
