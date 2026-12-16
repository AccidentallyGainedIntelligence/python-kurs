"""
Kapitel 03 – Grundlagen: Variablen, dynamische Typisierung und PEP 8 (Namensregeln).

Eine Variable ist ein benannter Speicherort für einen Wert.
In Python darf dieselbe Variable im Verlauf des Programms sogar ihren Typ wechseln.
"""

# ------------------------------------------------------------------------------
# 1. Initialisieren & Typwechsel zur Laufzeit
# ------------------------------------------------------------------------------
name = "wert"              # Startet als Text (str)
print(name, type(name))

name = 12                  # Dieselbe Variable speichert jetzt eine Ganzzahl (int)
print(name, type(name))

# ------------------------------------------------------------------------------
# 2. In-Place-Operatoren (+=) brauchen IMMER zuerst eine Initialisierung
# ------------------------------------------------------------------------------
# z += 1  # Fehler (NameError), weil z vorher noch gar nicht existiert!
z = 1     # Erst initialisieren ...
z += 1    # ... danach darf man += benutzen!
print("z nach Initialisierung und += 1:", z)

# ------------------------------------------------------------------------------
# 3. Gültige und ungültige Variablennamen (PEP 8 Style Guide)
# ------------------------------------------------------------------------------
# ERLAUBT (PEP 8 Standard = snake_case: alles klein, Wörter mit _ getrennt):
meine_variable = 10
a1 = 1  # Zahlen mitten im oder am Ende des Namens sind erlaubt

# VERBOTEN (führen sofort zu einem SyntaxError):
# 1a = 0     -> darf NICHT mit einer Zahl beginnen
# if = 1     -> reserviertes Python-Schlüsselwort
# a-b = 1    -> Bindestrich wird als Minus-Zeichen gelesen
# a b = 1    -> Leerzeichen im Namen nicht erlaubt

# ------------------------------------------------------------------------------
# 4. Mehrere Variablen in einer Zeile (z. B. praktisch beim Tauschen)
# ------------------------------------------------------------------------------
a, b, c, d = 1, 2, 3, 4
print("Mehrere Variablen:", a, b, c, d)

# Klassischer Python-Trick: zwei Werte tauschen ohne Hilfsvariable
a, b = b, a
print("Nach dem Tausch (a, b):", a, b)
