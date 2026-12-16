"""Kapitel 02 · Theorie 2: Syntax (Schreibregeln) und Einrückung in Python."""


# Einrückungsebenen: 4 Leerzeichen pro Block nach einem Doppelpunkt (:)
def funktion():
    """Zeigt, wie Python anhand der 4 Leerzeichen erkennt, was zusammengehört."""
    print("Start der Funktion (Ebene 1)")
    if True:
        print("  Ebene 2 – innerhalb der 1. if-Bedingung")
        if True:
            print("    Ebene 3 – innerhalb der 2. if-Bedingung")
            if True:
                print("      Ebene 4 – innerhalb der 3. if-Bedingung")
            print("    Zurück auf Ebene 3")
        print("  Zurück auf Ebene 2")
    print("Zurück auf Ebene 1")


# Nicht eingerückt: gehört nicht mehr zur Funktion
print("Vor dem Funktionsaufruf")
funktion()

# Semikolon (;) ist technisch möglich, aber zwei eigene Zeilen sind lesbarer
print("Hallo"); print("Welt")

print("Hallo")
print("Welt")
