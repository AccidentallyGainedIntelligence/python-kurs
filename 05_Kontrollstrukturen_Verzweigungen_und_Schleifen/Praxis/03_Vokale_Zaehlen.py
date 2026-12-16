"""
Kapitel 05 – Praxisaufgabe: Vokale in einer Benutzereingabe zählen.

Aufgabe:
Einen beliebigen Text über input() einlesen und zählen, wie oft die
Vokale a, e, i, o und u (unabhängig von Groß- und Kleinschreibung) darin
vorkommen.
"""

# Praxisbeispiel: Zeichen- und Textanalyse in Textverarbeitungsprogrammen, Eingabefeldern oder Auswertungs-Tools
# (z. B. Zeichenzähler, Prüfung von Eingaben auf bestimmte Zeichengruppen oder Auswerten von Logdateien).
# Das vorherige Umwandeln mit .lower() entspricht einer Suche ohne Beachtung der Groß- und Kleinschreibung.

# Eingabetext der Benutzerin bzw. des Benutzers als String einlesen.
text = input("Bitte einen Text eingeben: ")

# Alle gesuchten Vokale als Kleinbuchstaben festlegen.
vokale = "aeiou"

# Zählvariable startet bei 0 und wird für jeden gefundenen Vokal um 1 erhöht.
anzahl = 0

# text.lower() wandelt den gesamten Text vorübergehend in Kleinbuchstaben um (z. B. "A" -> "a").
# Dadurch müssen wir Groß- und Kleinbuchstaben nicht doppelt prüfen.
# Die for-Schleife durchläuft den Text Zeichen für Zeichen.
for zeichen in text.lower():
    # Der Operator "in" prüft, ob das aktuelle Zeichen im String "aeiou" vorkommt.
    if zeichen in vokale:
        # Kurzschreibweise für: anzahl = anzahl + 1
        anzahl += 1

# Gesamtergebnis per f-String formatiert ausgeben.
print(f"Anzahl der Vokale (a, e, i, o, u): {anzahl}")
