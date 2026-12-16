"""
Kapitel 03 – Grundlagen: Datentypen, Typprüfung und Typumwandlung (Konvertierung).

Ein Datentyp bestimmt:
1. Wie ein Wert im Speicher abgelegt wird.
2. Welche Rechen- oder Text-Operationen damit erlaubt sind (z. B. +, -, *, /).
"""

# ------------------------------------------------------------------------------
# 1. Numerische Datentypen (Zahlen)
# ------------------------------------------------------------------------------
mein_integer = 12             # Integer (int) = Ganzzahl
mein_float = 12.524870987     # Float = Kommazahl (immer mit Punkt statt Komma!)
mein_complex = 12.5j          # Complex = komplexe Zahl (nur zur Vollständigkeit)

# Runden mit round(WERT, NACHKOMMASTELLEN) -> rundet kaufmännisch AUF und AB
print("Gerundet auf 2 Stellen:", round(mein_float, 2))

# Große Zahlen lesbar schreiben (Unterstriche _ ignoriert Python einfach):
meine_grosse_zahl = 100_000_000_000
print("Große Zahl mit _:", meine_grosse_zahl)
print("Wissenschaftliche Notation (1e10 = 10 ** 10):", 1e10)   # ergibt float!
print("Achtung: 10e10 ist 10 * 10 ** 10 (100 Mrd.):", 10e10)

# ------------------------------------------------------------------------------
# 2. Boolescher Datentyp (Wahrheitswerte: True oder False)
# ------------------------------------------------------------------------------
mein_bool = True
mein_anderer_bool = False
# Entsteht z. B. automatisch bei Vergleichen:
print("Ist mein_integer == 10?", mein_integer == 10)  # False

# ------------------------------------------------------------------------------
# 3. Strings (Texte / Zeichenketten – sequenzieller Datentyp)
# ------------------------------------------------------------------------------
mein_string = "Hallo"
mein_anderer_string = 'Hallo'  # " und ' sind gleichwertig – bleib aber konsistent!

# "is" prüft Identität (liegen beide im selben Speicherbereich?)
print("Gleicher String im Speicher (is):", mein_string is mein_anderer_string)

# Anführungszeichen im Text anzeigen: jeweils die andere Sorte außen benutzen
print('Hallo Herr "Muster"')
print("Hallo Herr 'Muster'")
# Hinweis: Einen eigenen "char"-Typ für einzelne Zeichen gibt es in Python nicht.

# ------------------------------------------------------------------------------
# 4. Typen prüfen (type vs. isinstance)
# ------------------------------------------------------------------------------
print("\nTypen anzeigen mit type():")
print(type(mein_integer))  # <class 'int'>
print(type(mein_float))    # <class 'float'>
print(type(mein_bool))     # <class 'bool'>
print(type(mein_string))   # <class 'str'>

# Zum Vergleichen im Code IMMER isinstance() nutzen (sauberer als type() == type()):
print("Ist mein_integer ein int?", isinstance(mein_integer, int))

# ------------------------------------------------------------------------------
# 5. Typen umwandeln (Konvertierung / Casting)
# ------------------------------------------------------------------------------
print("\nTypumwandlungen:")
print("float -> int (schneidet Nachkomma ab!):", int(mein_float))
print("int -> float:", float(mein_integer))
print("int -> str:", str(mein_integer))
print("str -> int:", int("123"))
# Achtung: int("12a3") würde abstürzen (ValueError), weil "a" keine Ziffer ist!
