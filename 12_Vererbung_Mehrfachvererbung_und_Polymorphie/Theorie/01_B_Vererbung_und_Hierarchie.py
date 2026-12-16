"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 12 · THEORIE 1
  Vererbung verstehen: Basisklasse (Generalisierung) und Unterklasse
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie eine Unterklasse (z. B. Hund) Attribute und Methoden von
     einer Basisklasse (z. B. Tier) übernimmt und gezielt spezialisiert.
  2. Mit super() sowohl den Konstruktor als auch Methoden der Basisklasse
     sauber wiederverwenden, statt Code zu kopieren.
  3. Den Unterschied zwischen isinstance(objekt, Klasse) und
     issubclass(Unterklasse, Basisklasse) sicher anwenden können.

Stell dir eine Tierarzt-Praxis vor: Alle Tiere haben einen Namen, aber nur
Hunde bringen zusätzlich eine Rasse mit. Genau diese "Ist-ein"-Beziehung
modellieren wir per Vererbung:

                     ┌────────────────────────┐
                     │     Tier (Basis)       │  Generalisierung
                     │  name, beschreiben()   │
                     └───────────┬────────────┘
                                 │ erbt von ("Hund ist ein Tier")
                                 v
                     ┌────────────────────────┐
                     │     Hund (Unterklasse) │  Spezialisierung
                     │  + rasse               │
                     │  + eigenes beschreiben │
                     └────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Basisklasse  │ Auch Ober- oder Superklasse genannt: sammelt gemeinsame
               │ Eigenschaften und Methoden mehrerer verwandter Klassen.

  Unterklasse  │ Auch Subklasse genannt: schreibt "class Hund(Tier):", erbt
               │ alles von Tier und ergänzt eigene Details (Spezialisierung).

  super()      │ Verweist auf die übergeordnete Klasse, damit wir z. B.
               │ super().__init__(name) aufrufen statt Code zu duplizieren.

  isinstance() │ Prüft auf ein Objekt: Ist bello auch ein Tier? -> True!

  issubclass() │ Prüft auf zwei Klassen: Erbt die Klasse Hund von Tier? -> True!

Automatische Beispieltests (Doctests):
>>> hund = Hund("Bello", "Labrador")
>>> hund.beschreiben()
'Tier: Bello (Rasse: Labrador)'
>>> isinstance(hund, Tier) and issubclass(Hund, Tier)
True
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR BAUEN DIE ALLGEMEINE BASISKLASSE "Tier"
# ──────────────────────────────────────────────────────────────────────────────
#  Alle gemeinsamen Eigenschaften (hier der Name) legen wir einmalig in der
#  Basisklasse ab.

class Tier:
    """Basisklasse (Generalisierung) für gemeinsame Eigenschaften aller Tiere."""

    def __init__(self, name: str) -> None:
        self.name = name

    def beschreiben(self) -> str:
        """Methode der Basisklasse mit allgemeinem Rückgabewert."""
        return f"Tier: {self.name}"


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR SPEZIALISIEREN "Tier" ZUR UNTERKLASSE "Hund"
# ──────────────────────────────────────────────────────────────────────────────
#  In den runden Klammern hinter dem Klassennamen geben wir die Basisklasse an.
#  Per super() reichen wir den Namen nach oben durch und hängen die Rasse an.

class Hund(Tier):
    """Unterklasse (Spezialisierung), die von der Basisklasse ``Tier`` erbt."""

    def __init__(self, name: str, rasse: str) -> None:
        super().__init__(name)
        self.rasse = rasse

    def beschreiben(self) -> str:
        """Überschreibt ``beschreiben()`` und nutzt die geerbte Logik mit."""
        return f"{super().beschreiben()} (Rasse: {self.rasse})"


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    bello = Hund("Bello", "Labrador")
    print(bello.beschreiben())
    print("bello ist Instanz von Tier:", isinstance(bello, Tier))
    print("Hund ist Unterklasse von Tier:", issubclass(Hund, Tier))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Generalisierung und Spezialisierung:
#     Gemeinsame Merkmale wandern nach oben in die Basisklasse (Generalisierung);
#     spezifische Merkmale kommen in die Unterklasse (Spezialisierung, Ist-ein).
#
#  2. isinstance() vs. issubclass():
#     isinstance(bello, Tier) prüft die Typzugehörigkeit eines konkreten Objekts
#     inklusive Oberklassen; issubclass(Hund, Tier) prüft die Klassenbeziehung.
#
# ══════════════════════════════════════════════════════════════════════════════
