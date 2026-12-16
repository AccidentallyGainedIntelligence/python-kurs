"""Eigenes Modul ``mathetools.py`` fuer Kapitel 10 (Praxisaufgabe 6).

Aufgabenstellung:
Implementiere ein lokales Hilfsmodul ``mathetools.py`` mit Funktionen zur
Berechnung von Flaecheninhalt und Umfang fuer Kreis, Rechteck und Dreieck.
Das Modul wird in ``00_Alle_Aufgaben.py`` sowie ``06_Mathetools_Demo.py``
importiert und genutzt.

>>> round(kreis_flaeche(5), 2)
78.54
>>> round(kreis_umfang(5), 2)
31.42
>>> rechteck_flaeche(6, 8)
48.0
>>> rechteck_umfang(6, 8)
28.0
>>> dreieck_flaeche(5, 12, 13)
30.0
>>> dreieck_umfang(5, 12, 13)
30.0
"""

import math


def _pruefe_positiv(*werte: float) -> None:
    """Stellt sicher, dass alle geometrischen Laengen groesser als 0 sind."""
    if any(w <= 0 for w in werte):
        raise ValueError("Alle Seitenlaengen und Radien muessen groesser als 0 sein.")


# --- Kreis ---
def kreis_flaeche(radius: float) -> float:
    """Berechnet die Kreisflaeche A = pi * r^2."""
    _pruefe_positiv(radius)
    return math.pi * (radius ** 2)


def kreis_umfang(radius: float) -> float:
    """Berechnet den Kreisumfang U = 2 * pi * r."""
    _pruefe_positiv(radius)
    return 2.0 * math.pi * radius


# --- Rechteck ---
def rechteck_flaeche(breite: float, hoehe: float) -> float:
    """Berechnet die Rechteckflaeche A = breite * hoehe."""
    _pruefe_positiv(breite, hoehe)
    return float(breite * hoehe)


def rechteck_umfang(breite: float, hoehe: float) -> float:
    """Berechnet den Rechteckumfang U = 2 * (breite + hoehe)."""
    _pruefe_positiv(breite, hoehe)
    return float(2.0 * (breite + hoehe))


# --- Dreieck (allgemein ueber die drei Seitenlaengen a, b, c) ---
def _pruefe_dreieck(a: float, b: float, c: float) -> None:
    """Prueft die Dreiecksungleichung (Summe zweier Seiten > dritte Seite)."""
    _pruefe_positiv(a, b, c)
    if a + b <= c or a + c <= b or b + c <= a:
        raise ValueError("Diese drei Seitenlaengen bilden kein gueltiges Dreieck.")


def dreieck_umfang(a: float, b: float, c: float) -> float:
    """Berechnet den Dreiecksumfang U = a + b + c."""
    _pruefe_dreieck(a, b, c)
    return float(a + b + c)


def dreieck_flaeche(a: float, b: float, c: float) -> float:
    """Berechnet die Dreiecksflaeche mit der Formel von Heron."""
    _pruefe_dreieck(a, b, c)
    s = (a + b + c) / 2.0
    return math.sqrt(s * (s - a) * (s - b) * (s - c))
