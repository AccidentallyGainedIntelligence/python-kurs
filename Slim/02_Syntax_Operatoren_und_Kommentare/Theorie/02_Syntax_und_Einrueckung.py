"""Kapitel 02 – Grundlagen: Syntax (Schreibregeln) und Einrückung. (Slim)."""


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


print("Vor dem Funktionsaufruf")

funktion()

print("Hallo"); print("Welt")

print("Hallo")
print("Welt")
