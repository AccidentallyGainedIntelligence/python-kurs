"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 12 · THEORIE 3
  Mehrfachvererbung und die Suchreihenfolge MRO (Method Resolution Order)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie eine Unterklasse von zwei Basisklassen gleichzeitig erbt
     (hier: Multifunktionsgeraet erbt von Drucker und Scanner).
  2. Mit __mro__ und .mro() genau nachschauen können, in welcher Reihenfolge
     Python bei gleichnamigen Methoden sucht (links vor rechts).
  3. Wissen, warum Mehrfachvererbung in der Praxis sparsam (z. B. für kleine
     Mixins) eingesetzt wird.

Stell dir ein Bürogerät vor, das drucken UND scannen kann. Beide Basisklassen
besitzen eine Methode aktion(). Welche gewinnt? Python folgt strikt der MRO:

  Multifunktionsgeraet(Drucker, Scanner)
  Suchreihenfolge (__mro__):
  ┌───────────────────────┐   ┌───────────┐   ┌───────────┐   ┌──────────┐
  │ Multifunktionsgeraet  │──>│  Drucker  │──>│  Scanner  │──>│  object  │
  └───────────────────────┘   └───────────┘   └───────────┘   └──────────┘
                                 ^ Treffer für aktion()! (links vor rechts)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  MRO          │ Steht für "Method Resolution Order": die exakte, per
               │ C3-Linearisierung berechnete Suchreihenfolge für Methoden.

  __mro__      │ Klassenattribut (Tupel), das alle Klassen in der exakten
               │ Suchreihenfolge bis zur Wurzelklasse "object" auflistet.

  Mixin        │ Kleine, klar abgegrenzte Zusatzklasse, die eine einzelne
               │ Fähigkeit beisteuert (z. B. Protokollierung oder Export).

Automatische Beispieltests (Doctests):
>>> geraet = Multifunktionsgeraet("OfficeJet")
>>> geraet.aktion()
'Drucker-Ausgabe: OfficeJet'
>>> [cls.__name__ for cls in Multifunktionsgeraet.__mro__]
['Multifunktionsgeraet', 'Drucker', 'Scanner', 'object']
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR DEFINIEREN ZWEI EIGENSTÄNDIGE BASISKLASSEN MIT GLEICHER METHODE
# ──────────────────────────────────────────────────────────────────────────────

class Drucker:
    """Erste Basisklasse mit eigener Methode ``aktion()``."""

    def __init__(self, modell: str) -> None:
        self.modell = modell

    def aktion(self) -> str:
        return f"Drucker-Ausgabe: {self.modell}"


class Scanner:
    """Zweite Basisklasse mit gleichnamiger Methode ``aktion()``."""

    def aktion(self) -> str:
        return "Scanner liest Dokument ein."

    def scanne(self) -> str:
        return "Dokument als PDF gespeichert."


# ──────────────────────────────────────────────────────────────────────────────
#  2 · MEHRFACHVERERBUNG: REIHENFOLGE IN DEN KLAMMERN ENTSCHEIDET
# ──────────────────────────────────────────────────────────────────────────────
#  Weil Drucker links vor Scanner steht, findet Python aktion() zuerst in
#  Drucker; scanne() dagegen gibt es nur in Scanner und wird dort gefunden.

class Multifunktionsgeraet(Drucker, Scanner):
    """Erbt zuerst von ``Drucker``, dann von ``Scanner``."""


# ──────────────────────────────────────────────────────────────────────────────
#  3 · MRO UND METHODENAUFRUFE LIVE IM TERMINAL PRÜFEN
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    mfd = Multifunktionsgeraet("OfficeJet")
    print("aktion():", mfd.aktion())
    print("scanne():", mfd.scanne())
    print("MRO:", [c.__name__ for c in Multifunktionsgeraet.mro()])


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Method Resolution Order (MRO):
#     Bei Mehrfachvererbung bestimmt Python die Suchreihenfolge deterministisch
#     per C3-Linearisierung (links vor rechts); abrufbar über Klasse.__mro__
#     oder Klasse.mro().
#
#  2. Wurzelklasse object:
#     Jede Python-Klasse erbt am Ende der MRO-Kette automatisch von object.
#
#  3. Best Practice:
#     Mehrfachvererbung sparsam und gezielt (bevorzugt für kleine Mixins)
#     einsetzen, um schwer überschaubare Namenskonflikte zu vermeiden.
#
# ══════════════════════════════════════════════════════════════════════════════
