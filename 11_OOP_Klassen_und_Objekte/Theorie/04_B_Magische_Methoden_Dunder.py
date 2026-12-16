"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 11 · THEORIE 4
  Magische Methoden (Dunder) und Operatorüberladung für eigene Fachklassen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit __str__ und __repr__ sprechende Textausgaben für Benutzer und
     Debugging bereitstellen.
  2. Arithmetische Operatoren (+, -, +=) sauber über __add__, __sub__ und
     __iadd__ auf eigenen Objekten definieren.
  3. Vergleichsoperatoren (==, <, >) über __eq__, __lt__ und __gt__ ergänzen
     und falsche Typen korrekt mit NotImplemented abweisen.

Ohne Dunder-Methoden druckt Python bei einem eigenen Objekt nur eine kryptische
Speicheradresse, und "hinweg + rueckweg" stürzt ab. Mit Dunder-Methoden fühlt
sich unsere eigene Klasse "Strecke" so natürlich an wie eine normale Zahl:

  ┌───────────────────────┬───────────────────────────────────────────────┐
  │ Ausdruck im Code      │ Python ruft automatisch diese Methode auf     │
  ├───────────────────────┼───────────────────────────────────────────────┤
  │ print(s1) / str(s1)   │ s1.__str__()     -> '120 km'                  │
  │ repr(s1)              │ s1.__repr__()    -> 'Strecke(kilometer=120)'  │
  │ s1 + s2 / s1 - s2     │ __add__ / __sub__ -> neue Strecke             │
  │ s1 += s2              │ __iadd__         -> ändert s1 & gibt self zur.│
  │ s1 == s2 / < / >      │ __eq__ / __lt__ / __gt__ -> True oder False   │
  └───────────────────────┴───────────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Dunder-Methode │ Steht für "Double Underscore" (doppelter Unterstrich vorn
                 │ und hinten, z. B. __add__); Python ruft sie automatisch auf.

  __str__/__repr__│ __str__ liefert eine hübsche Ausgabe für Menschen (print);
                 │ __repr__ liefert eine eindeutige Entwickler-Darstellung.

  NotImplemented │ Spezieller Rückgabewert, wenn "other" nicht den passenden
                 │ Typ hat – Python kann dann sauber einen TypeError melden.

  In-Place (+=)  │ Verändert das bestehende Objekt direkt im Speicher; bei
                 │ __iadd__ ist "return self" zwingend Pflicht!

Automatische Beispieltests (Doctests):
>>> s1 = Strecke(120)
>>> s2 = Strecke(80)
>>> str(s1)
'120 km'
>>> repr(s1)
'Strecke(kilometer=120)'
>>> s3 = s1 + s2
>>> (s3.kilometer, s1.kilometer)
(200, 120)
>>> (s1 - s2).kilometer
40
>>> s1 += s2
>>> s1.kilometer
200
>>> (s1 == s3, s2 < s1, s1 > s2)
(True, True, True)
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR BAUEN DIE FACHKLASSE "Strecke" MIT ALLEN WICHTIGEN DUNDER-METHODEN
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst richten wir den Konstruktor und die beiden Textmethoden ein, danach
#  folgen Rechnen (+, -, +=) und Vergleichen (==, <, >).

class Strecke:
    """Fachklasse für eine Wegstrecke in Kilometern mit Dunder-Methoden."""

    def __init__(self, kilometer: int) -> None:
        """Initialisiert die Strecke mit einer Kilometerzahl."""
        self.kilometer: int = kilometer

    # --- Textdarstellung für Benutzer und Debugging ---

    def __str__(self) -> str:
        """Lesbare Ausgabe für Benutzer (wird von ``print()`` und ``str()`` genutzt)."""
        return f"{self.kilometer} km"

    def __repr__(self) -> str:
        """Eindeutige Darstellung für Debugging und interaktiven Interpreter."""
        return f"Strecke(kilometer={self.kilometer})"

    # --- Arithmetische Operatoren (+ und -) erzeugen neue Strecken ---

    def __add__(self, other: object) -> "Strecke":
        """Überlädt ``+`` und liefert eine NEUE ``Strecke`` ohne ``self`` zu ändern."""
        if not isinstance(other, Strecke):
            return NotImplemented
        return Strecke(self.kilometer + other.kilometer)

    def __sub__(self, other: object) -> "Strecke":
        """Überlädt ``-`` und liefert die Differenz als NEUE ``Strecke``."""
        if not isinstance(other, Strecke):
            return NotImplemented
        return Strecke(self.kilometer - other.kilometer)

    # --- Erweiterte Zuweisung (+=) verändert self direkt und gibt self zurück ---

    def __iadd__(self, other: object) -> "Strecke":
        """Überlädt ``+=`` und verändert das bestehende Objekt direkt (In-Place)."""
        if not isinstance(other, Strecke):
            return NotImplemented
        self.kilometer += other.kilometer
        return self

    # --- Vergleichsoperatoren (==, <, >) ---

    def __eq__(self, other: object) -> bool:
        """Überlädt ``==``: Zwei Strecken sind gleich bei identischer Kilometerzahl."""
        if not isinstance(other, Strecke):
            return NotImplemented
        return self.kilometer == other.kilometer

    def __lt__(self, other: object) -> bool:
        """Überlädt ``<`` (kleiner als): Vergleicht die Kilometerzahlen."""
        if not isinstance(other, Strecke):
            return NotImplemented
        return self.kilometer < other.kilometer

    def __gt__(self, other: object) -> bool:
        """Überlädt ``>`` (größer als): Vergleicht die Kilometerzahlen."""
        if not isinstance(other, Strecke):
            return NotImplemented
        return self.kilometer > other.kilometer


# ──────────────────────────────────────────────────────────────────────────────
#  2 · ALLE OPERATOREN LIVE IM TERMINAL AUSPROBIEREN
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    hinweg = Strecke(120)
    rueckweg = Strecke(80)

    print("str(hinweg): ", str(hinweg))
    print("repr(hinweg):", repr(hinweg))

    gesamt = hinweg + rueckweg
    differenz = hinweg - rueckweg
    print("hinweg + rueckweg =", gesamt)
    print("hinweg - rueckweg =", differenz)

    hinweg += Strecke(30)
    print("Nach hinweg += 30 km:", hinweg)

    print("hinweg > rueckweg:", hinweg > rueckweg)
    print("rueckweg < hinweg:", rueckweg < hinweg)
    print("gesamt == Strecke(200):", gesamt == Strecke(200))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. __str__ vs. __repr__:
#     __str__ erzeugt eine benutzerfreundliche Ausgabe (genutzt von print/str);
#     __repr__ liefert eine eindeutige, möglichst rekonstruierbare Darstellung
#     für Debugging und Entwickler.
#
#  2. __add__ vs. __iadd__:
#     __add__ (+) lässt beide Operanden unverändert und gibt ein neues Objekt
#     zurück; __iadd__ (+=) verändert das Zielobjekt In-Place und muss zwingend
#     self zurückgeben.
#
#  3. Typsicherheit mit NotImplemented:
#     Passt der Datentyp von other nicht zur Klasse, gibt die Dunder-Methode
#     NotImplemented zurück (nicht False und keinen manuellen Absturz).
#
# ══════════════════════════════════════════════════════════════════════════════
