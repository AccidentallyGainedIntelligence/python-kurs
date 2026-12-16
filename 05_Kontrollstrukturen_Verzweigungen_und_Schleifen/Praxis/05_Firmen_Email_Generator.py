"""
Kapitel 05 – Praxisaufgabe: Automatischer Firmen-E-Mail-Generator.

Aufgabe:
Vorname, Nachname und Abteilung (z. B. IT, Support, Vertrieb) einlesen,
bereinigen und nach einem festen Namensschema zu einer Firmen-E-Mail-Adresse
zusammensetzen (z. B. Clara, Lindner, Support -> clara.lindner-support@beispiel-gmbh.de).
"""

# Praxisbeispiel: Automatisiertes Mitarbeiter-Onboarding in der IT-Administration (z. B. Active Directory,
# Microsoft 365 oder HR-Systeme wie Personio/SAP). Beim Anlegen eines neuen Kontos erzeugt das System aus
# Vorname, Nachname und Abteilung automatisch eine einheitliche, bereinigte Firmen-E-Mail-Adresse.

# Eingaben abfragen und direkt bereinigen:
# .strip() entfernt versehentliche Leerzeichen am Anfang und Ende der Eingabe.
# .lower() wandelt alle Buchstaben in Kleinbuchstaben um (z. B. "Clara" -> "clara", "IT" -> "it"),
# weil E-Mail-Adressen üblicherweise kleingeschrieben werden.
vorname = input("Vorname: ").strip().lower()
nachname = input("Nachname: ").strip().lower()
abteilung = input("Abteilung (z. B. IT, Support, Vertrieb): ").strip().lower()

# Mit einem f-String die einzelnen Bestandteile nach dem vorgegebenen Muster zusammensetzen:
# Punkt zwischen Vor- und Nachname, Bindestrich vor der Abteilung, danach "@beispiel-gmbh.de".
email = f"{vorname}.{nachname}-{abteilung}@beispiel-gmbh.de"

# Fertige E-Mail-Adresse auf der Konsole ausgeben.
print("Generierte E-Mail-Adresse:", email)
