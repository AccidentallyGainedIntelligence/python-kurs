"""
Kapitel 04 – Praxisaufgabe: Palindrom-Prüfung (True oder False).

Aufgabe:
Prüfen, ob ein eingegebenes Wort unabhängig von Groß- und Kleinschreibung
vorwärts wie rückwärts identisch gelesen wird (z. B. "Radar" oder "Lagerregal"),
und das Ergebnis als Wahrheitswert (True/False) ausgeben.
"""

# input(...) zeigt die Eingabeaufforderung an und liest die Tastatureingabe als String (Zeichenkette) ein.
# .strip() entfernt versehentliche Leerzeichen am Anfang und am Ende der Eingabe.
eingabe = input("Gib ein Wort ein (z. B. Radar): ").strip()

# .lower() wandelt alle Großbuchstaben in Kleinbuchstaben um (z. B. "Radar" wird zu "radar").
# So beeinflusst die Groß- und Kleinschreibung den Vergleich nicht.
# Praxisbeispiel: Bei Login-Formularen, E-Mail-Feldern und Suchleisten auf Webseiten bereinigen .strip() und .lower() die Eingabe, damit versehentliche Leerzeichen oder Großbuchstaben nicht zu Fehlern führen.
klein = eingabe.lower()

# Slicing mit [start:stop:step] und negativem Schritt -1 liest den String rückwärts von hinten nach vorn.
# Weil start und stop leer bleiben, wird der gesamte String umgedreht.
# Der Vergleichsoperator == prüft auf Gleichheit und liefert einen Boolean (Wahrheitswert: True oder False).
# Praxisbeispiel: Textumkehrung und direkter Zeichenvergleich werden z. B. in Prüfsummen- und Kennungsprüfungen, DNA-Sequenzanalysen oder Wortspielen eingesetzt.
ist_palindrom = klein == klein[::-1]

# Gibt das Ergebnis (True für Palindrom, False sonst) in der Konsole aus.
print(ist_palindrom)
