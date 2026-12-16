"""
Kapitel 05 – Praxisaufgabe: Gestaffelte Steuerberechnung nach Einkommensstufen.

Aufgabe:
Ein Jahreseinkommen einlesen und die Einkommensteuer stufenweise berechnen:
- Einkommen <= 12.000 €:          0 % Steuer (Grundfreibetrag)
- 12.001 € bis 32.000 €:         10 % auf den Betrag über 12.000 €
- 32.001 € bis 62.000 €:         20 % auf den Betrag über 32.000 € + 10 % auf 20.000 €
- Einkommen > 62.000 €:          30 % auf den Betrag über 62.000 € + 20 % auf 30.000 € + 10 % auf 20.000 €

Beispiele:
- 47.000 € -> 5.000 € Steuer
- 72.000 € -> 11.000 € Steuer
"""

# Praxisbeispiel: Progressiver Lohn- und Einkommensteuerrechner (z. B. in Lohnabrechnungs-Software, DATEV
# oder Online-Steuerrechnern) sowie gestaffelte Preistarife (etwa Strom-, Wasser- oder Versandkostenstaffeln).
# Wichtig dabei: Jeder Einkommensabschnitt wird nur mit seinem eigenen Prozentsatz berechnet, nicht der Gesamtbetrag.

# Einkommen einlesen und mit float(...) in eine Kommazahl umwandeln, damit auch Cent-Beträge funktionieren.
einkommen = float(input("Einkommen in Euro: "))

# Die if/elif/else-Kette prüft die Steuerstufen von unten nach oben.
# Sobald eine Bedingung zutrifft, wird nur dieser Zweig ausgeführt und alle weiteren werden übersprungen.
if einkommen <= 12000:
    # Stufe 1: Bis 12.000 € fällt keine Steuer an (Grundfreibetrag).
    steuer = 0.0
elif einkommen <= 32000:
    # Stufe 2 (12.001 € bis 32.000 €): Nur der Anteil oberhalb von 12.000 € wird mit 10 % (0.10) besteuert.
    steuer = (einkommen - 12000) * 0.10
elif einkommen <= 62000:
    # Stufe 3 (32.001 € bis 62.000 €):
    # - Für den kompletten Bereich von 12.000 € bis 32.000 € (= 20.000 € Breite) fallen 10 % an (= 2.000 €).
    # - Für den Anteil oberhalb von 32.000 € fallen 20 % (0.20) an.
    steuer = 20000 * 0.10 + (einkommen - 32000) * 0.20
else:
    # Stufe 4 (über 62.000 €):
    # - Bereich 12.000 € bis 32.000 € (20.000 € Breite) mit 10 % (= 2.000 €)
    # - Bereich 32.000 € bis 62.000 € (30.000 € Breite) mit 20 % (= 6.000 €)
    # - Alles oberhalb von 62.000 € mit 30 % (0.30).
    steuer = 20000 * 0.10 + 30000 * 0.20 + (einkommen - 62000) * 0.30

# Formatierung ",.2f" im f-String: Tausendertrennzeichen (Komma) und genau 2 Nachkommastellen.
print(f"Einkommen: {einkommen:,.2f} € | Steuer: {steuer:,.2f} €")
