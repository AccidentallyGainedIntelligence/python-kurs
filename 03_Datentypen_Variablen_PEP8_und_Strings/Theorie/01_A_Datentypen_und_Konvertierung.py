"""Kapitel 03 · Theorie 1: Datentypen, Typprüfung und Typumwandlung (Konvertierung)."""

# Numerische Datentypen: int, float, complex sowie Unterstriche und 1e10
mein_integer = 12
mein_float = 12.524870987
mein_complex = 12.5j

print("Gerundet auf 2 Stellen:", round(mein_float, 2))

meine_grosse_zahl = 100_000_000_000
print("Große Zahl mit _:", meine_grosse_zahl)
print("Wissenschaftliche Notation (1e10 = 10 ** 10):", 1e10)
print("Achtung: 10e10 ist 10 * 10 ** 10 (100 Mrd.):", 10e10)

# Boolescher Datentyp (True / False)
mein_bool = True
mein_anderer_bool = False
print("Ist mein_integer == 10?", mein_integer == 10)

# Strings (Zeichenketten) und Identitätsprüfung mit is
mein_string = "Hallo"
mein_anderer_string = 'Hallo'
print("Gleicher String im Speicher (is):", mein_string is mein_anderer_string)
print('Hallo Herr "Muster"')
print("Hallo Herr 'Muster'")

# Typprüfung mit type() und isinstance()
print("\nTypen anzeigen mit type():")
print(type(mein_integer))
print(type(mein_float))
print(type(mein_bool))
print(type(mein_string))
print("Ist mein_integer ein int?", isinstance(mein_integer, int))

# Typumwandlung (Konvertierung / Casting)
print("\nTypumwandlungen:")
print("float -> int (schneidet Nachkomma ab!):", int(mein_float))
print("int -> float:", float(mein_integer))
print("int -> str:", str(mein_integer))
print("str -> int:", int("123"))
