"""
Kapitel 06 – Grundlagen: Bedingungen mit in und not in.

Kernpunkte:
- if x in y: prüft, ob x in der Sequenz y enthalten ist (Ergebnis: True oder False).
- for x in y: durchläuft jedes Element von y nacheinander.
- not in prüft in einem Schritt, ob ein Wert NICHT enthalten ist.
"""

# --- 1. Mitgliedschaft in einer Liste prüfen ---
# Praxisbeispiel: Wie eine Berechtigungsprüfung in einer App, die testet,
# ob die aktuelle Benutzerrolle in der Liste erlaubter Rollen vorkommt.
erlaubte_werte = [1, 2, 3]
wert = 3
print("Ist 3 in [1, 2, 3]?", wert in erlaubte_werte)

# --- 2. Schnittmenge zweier Listen mit for + in ---
# Praxisbeispiel: Wie beim Abgleich zweier Produktlisten im Warenwirtschaftssystem,
# um herauszufinden, welche Artikel in beiden Lagern vorrätig sind.
liste_1 = [1, 2, 3, 5, 8]
liste_2 = [4, 6, 2, 8, 1]
print("\nGemeinsame Zahlen in beiden Listen:")
for zahl in liste_1:
    if zahl in liste_2:
        print(f"{zahl} ist auch in liste_2")

# --- 3. in bei Strings (Teiltext und einzelne Zeichen) ---
# Praxisbeispiel: Wie eine einfache Spam- oder Schlagwort-Prüfung in E-Mail-Betreffzeilen.
text = "Hallo Welt"
if "Welt" in text:
    print("\nTeiltext 'Welt' gefunden!")

# --- 4. Negation mit not in ---
# Praxisbeispiel: Wie ein Registrierungsformular, das prüft,
# ob ein gewünschter Benutzername noch nicht in der Liste vergebener Namen steht.
if 9 not in erlaubte_werte:
    print("9 ist nicht in der Liste enthalten.")
