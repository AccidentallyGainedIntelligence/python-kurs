"""Kapitel 05 – Praxis 5: Automatischer Firmen-E-Mail-Generator."""

# Benutzereingaben einlesen, Randleerzeichen entfernen und kleinschreiben
vorname = input("Vorname: ").strip().lower()
nachname = input("Nachname: ").strip().lower()
abteilung = input("Abteilung (z. B. IT, Support, Vertrieb): ").strip().lower()

# Firmen-E-Mail-Adresse nach festem Muster per f-String zusammensetzen
email = f"{vorname}.{nachname}-{abteilung}@beispiel-gmbh.de"

print("Generierte E-Mail-Adresse:", email)
