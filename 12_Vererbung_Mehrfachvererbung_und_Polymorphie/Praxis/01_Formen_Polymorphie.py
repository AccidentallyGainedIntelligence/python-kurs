"""Kapitel 12 – Aufgabe 1: Basisklasse ``Form`` und Polymorphie.

Aufgabenstellung:
Entwerfen Sie eine Basisklasse ``Form`` mit einer Methode ``zeichnen()`` und
leiten Sie daraus die drei Unterklassen ``Kreis``, ``Dreieck`` und
``Rechteck`` ab. Jede Unterklasse gibt beim Zeichnen eine eigene Darstellung
zurueck (z. B. mit Unicode-Symbolen ``◯``, ``△``, ``▭``). Pruefen Sie das
polymorphe Verhalten mithilfe einer freien Funktion ``zeichne_alle(formen)``.

>>> zeichne_alle([Kreis(), Dreieck(), Rechteck()], mit_ausgabe=False)
['◯ Kreis', '△ Dreieck', '▭ Rechteck']
"""

# =============================================================================
# KERNTHEMA: VERERBUNG, METHODENÜBERSCHREIBUNG (OVERRIDE) UND POLYMORPHIE
# -----------------------------------------------------------------------------
# Praxisbezug:
# In Grafikprogrammen, CAD-Systemen oder PDF-Export-Schnittstellen werden viele
# verschiedene Elemente (Kreise, Rechtecke, Texte, Tabellen) in einer einzigen
# Liste gespeichert. Das Export-Modul ruft auf jedem Element einfach dieselbe
# Methode (z. B. zeichnen()) auf, ohne vorher mit langen if/elif-Ketten zu
# prüfen, um welche konkrete Form es sich handelt. Genau das ist Polymorphie.
# =============================================================================


# Basisklasse (auch Oberklasse genannt):
# Sie legt die gemeinsame Schnittstelle für alle geometrischen Formen fest.
# Jede Form soll eine Methode namens zeichnen() anbieten.
class Form:
    """Basisklasse fuer geometrische Formen."""

    # Methode (eine Funktion, die zu einer Klasse gehört):
    # - self steht immer für das konkrete Objekt (die Instanz), auf dem die
    #   Methode gerade aufgerufen wird.
    # - -> str ist eine Typannotation (Type Hint) und dokumentiert den
    #   Rückgabewert: Diese Methode liefert eine Zeichenkette (String) zurück.
    def zeichnen(self) -> str:
        """Platzhalter-Methode, die in jeder Unterklasse ueberschrieben wird."""
        # Standard-Rückgabewert, falls eine Unterklasse die Methode vergisst
        # zu überschreiben oder jemand direkt ein allgemeines Form-Objekt nutzt.
        return "Unbekannte Form"


# Unterklasse (auch Subklasse genannt):
# Durch (Form) in Klammern erbt Kreis alle Eigenschaften und Methoden der
# Oberklasse Form (Vererbung / Spezialisierung).
class Kreis(Form):
    """Unterklasse fuer einen Kreis (Methodenueberschreibung von ``zeichnen``)."""

    # Methodenüberschreibung (engl. Override):
    # Die Methode trägt exakt denselben Namen und dieselbe Signatur wie in der
    # Basisklasse Form, ersetzt dort aber das Verhalten durch eine eigene
    # Implementierung speziell für einen Kreis.
    def zeichnen(self) -> str:
        return "◯ Kreis"


# Zweite Unterklasse von Form:
# Auch Dreieck überschreibt zeichnen() mit seiner eigenen Darstellung.
class Dreieck(Form):
    """Unterklasse fuer ein Dreieck."""

    def zeichnen(self) -> str:
        return "△ Dreieck"


# Dritte Unterklasse von Form:
# Rechteck implementiert ebenfalls dieselbe Schnittstelle zeichnen().
class Rechteck(Form):
    """Unterklasse fuer ein Rechteck."""

    def zeichnen(self) -> str:
        return "▭ Rechteck"


# Freie Funktion (steht außerhalb einer Klasse, bekommt daher kein self):
# Unterscheidung:
# - Funktion = eigenständiger Funktionsblock außerhalb einer Klasse.
# - Methode  = Funktion innerhalb einer Klasse (arbeitet auf einem Objekt).
#
# Übergabeparameter:
# - formen: list[Form] -> eine Liste mit Objekten vom Typ Form oder einer
#   ihrer Unterklassen (Kreis, Dreieck, Rechteck).
# - mit_ausgabe: bool = True -> Wahrheitswert (Boolean) mit Standardwert True;
#   so kann man im Test (Doctest) die Konsolenausgabe stumm schalten.
# Rückgabewert:
# - -> list[str] -> liefert alle erzeugten Texte gesammelt als Liste zurück.
def zeichne_alle(formen: list[Form], mit_ausgabe: bool = True) -> list[str]:
    """Ruft polymorph ``zeichnen()`` auf jedem Objekt in ``formen`` auf."""
    # Leere Ergebnisliste anlegen, um alle Rückgabewerte strukturiert zu sammeln.
    # Praxisbezug: Rückgabewerte lassen sich automatisch testen und weiterverarbeiten,
    # reine print()-Ausgaben nicht.
    darstellungen: list[str] = []

    # Kontrollstruktur (for-Schleife): verarbeitet jedes Objekt der Liste nacheinander.
    for form in formen:
        # POLYMORPHIE (Vielgestaltigkeit) in Aktion:
        # Der Aufruf form.zeichnen() sieht immer gleich aus. Python prüft jedoch
        # zur Laufzeit, von welcher Unterklasse das jeweilige Objekt stammt, und
        # führt automatisch die passende Methode aus (Kreis, Dreieck oder Rechteck).
        text = form.zeichnen()

        # Das Ergebnis an die Rückgabeliste anhängen.
        darstellungen.append(text)

        # Nur wenn mit_ausgabe True ist, wird das Ergebnis auch auf dem Bildschirm gezeigt.
        if mit_ausgabe:
            print(text)

    # Gesammelte Liste an den Aufrufer zurückgeben.
    return darstellungen


# Einstiegspunkt bei direktem Programmstart:
# Dieser Block wird NUR ausgeführt, wenn man diese Datei direkt startet
# (z. B. `python3 01_Formen_Polymorphie.py`), aber NICHT, wenn die Datei von
# einer anderen Datei (wie 00_Alle_Aufgaben.py) importiert wird.
if __name__ == "__main__":
    # Erzeugt drei konkrete Objekte (Instanzen) und übergibt sie als Liste.
    zeichne_alle([Kreis(), Dreieck(), Rechteck()])
