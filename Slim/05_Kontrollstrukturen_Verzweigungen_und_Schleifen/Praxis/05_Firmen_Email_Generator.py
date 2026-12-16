"""Kapitel 05 – Praxisaufgabe: Automatischer Firmen-E-Mail-Generator. (Slim)."""


vorname = input("Vorname: ").strip().lower()
nachname = input("Nachname: ").strip().lower()
abteilung = input("Abteilung (z. B. IT, Support, Vertrieb): ").strip().lower()

email = f"{vorname}.{nachname}-{abteilung}@beispiel-gmbh.de"

print("Generierte E-Mail-Adresse:", email)
