"""
Kapitel 08 – Theorie 01: Funktionen definieren, benennen und aufrufen (`def`).

Merksaetze:
- Funktionen fassen wiederkehrende Aufgaben unter einem sprechenden Namen zusammen
  (einmal aendern statt ueberall Copy-Paste).
- Code innerhalb einer Funktion laeuft erst, wenn die Funktion mit `()` aufgerufen wird.
- Eingebaute Namen wie `print` oder `len` niemals ueberschreiben!
- `pass` oder `...` dienen als leerer Platzhalter fuer noch unfertige Funktionen.

>>> berechne_flaeche_rechteck(4, 12)
48
>>> find_max([7, 2, 9, 4, 6])
9
>>> find_max([-11, -3, -8])
-3
>>> find_max([]) is None
True
"""


# ---------------------------------------------------------------------------
# 1. Wiederverwendbare Funktion statt Copy-Paste
# ---------------------------------------------------------------------------
# Praxisbeispiel: Berechnung von Raum- oder Bildschirmflaechen – bei 1000
# Eintraegen reicht eine einzige Funktionsdefinition statt tausender Kopien.
def berechne_flaeche_rechteck(breite: float, hoehe: float) -> float:
    """Berechnet die Flaeche eines Rechtecks aus Breite und Hoehe."""
    return breite * hoehe


def sag_hallo() -> None:
    """Einfache Funktion ohne Parameter – die runden Klammern () sind Pflicht."""
    print("Hallo aus der Funktion!")


def mache_nichts() -> None:
    """Leere Platzhalter-Funktion mit `pass` (gibt automatisch None zurueck)."""
    pass


# ---------------------------------------------------------------------------
# 2. Uebung: Groessten Wert einer Liste per Schleife ermitteln
# ---------------------------------------------------------------------------
# Aufgabe:
# Implementiere eine Funktion `find_max(numbers)`, die den hoechsten Wert einer
# Zahlenliste liefert. Bei einer leeren Liste soll `None` zurueckgegeben werden.
# Nutze dafuer eine eigene Schleife statt der eingebauten Funktion `max()`.
def find_max(numbers: list[float]) -> float | None:
    """Sucht per Schleife den groessten Wert in einer Liste (None wenn leer)."""
    if not numbers:
        return None

    maximum = numbers[0]
    for zahl in numbers[1:]:
        if zahl > maximum:
            maximum = zahl
    return maximum


if __name__ == "__main__":
    rechtecke = {
        "erstes Rechteck": (4, 12),
        "zweites Rechteck": (3, 8),
        "drittes Rechteck": (6, 5),
    }
    for name, (b, h) in rechtecke.items():
        print(f"Die Flaeche von {name} ist:", berechne_flaeche_rechteck(b, h))

    sag_hallo()
    print("Rueckgabe von mache_nichts():", mache_nichts())
    print("find_max([7, 2, 9, 4, 6]):", find_max([7, 2, 9, 4, 6]))
    print("find_max([]):", find_max([]))
