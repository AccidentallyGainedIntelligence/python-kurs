"""Kapitel 05 – Praxisaufgabe: Gestaffelte Steuerberechnung nach Einkommensstufen. (Slim)."""


einkommen = float(input("Einkommen in Euro: "))

if einkommen <= 12000:
    steuer = 0.0
elif einkommen <= 32000:
    steuer = (einkommen - 12000) * 0.10
elif einkommen <= 62000:
    steuer = 20000 * 0.10 + (einkommen - 32000) * 0.20
else:
    steuer = 20000 * 0.10 + 30000 * 0.20 + (einkommen - 62000) * 0.30

print(f"Einkommen: {einkommen:,.2f} € | Steuer: {steuer:,.2f} €")
