"""
Kapitel 02 – Grundlagen: Syntax (Schreibregeln) und Einrückung.

In Python markiert ein Doppelpunkt (:) den Beginn eines Code-Blocks.
Alles, was zu diesem Block gehört, MUSS eingerückt sein (Standard: 4 Leerzeichen).
"""

# ------------------------------------------------------------------------------
# 1. Einrückungsebenen (Blöcke in Blöcken)
# ------------------------------------------------------------------------------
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


# Diese Zeile ist NICHT eingerückt -> gehört also NICHT mehr zur Funktion!
print("Vor dem Funktionsaufruf")

# Erst wenn wir die Funktion mit () aufrufen, läuft der eingerückte Code darin ab:
funktion()

# ------------------------------------------------------------------------------
# 2. Semikolon (;) – technisch möglich, aber bitte vermeiden!
# ------------------------------------------------------------------------------
# Mit ";" könnte man zwei Befehle in eine Zeile quetschen – das ist aber schlecht lesbar:
print("Hallo"); print("Welt")

# Besser und sauberer sind immer zwei eigene Zeilen:
print("Hallo")
print("Welt")
