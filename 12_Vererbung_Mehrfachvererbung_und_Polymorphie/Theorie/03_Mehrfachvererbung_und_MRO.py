"""Kapitel 12 – Theorie 3: Mehrfachvererbung und Method Resolution Order (MRO).

Bei der Mehrfachvererbung erbt eine Unterklasse von zwei oder mehr Basisklassen.
Python bestimmt die genaue Suchreihenfolge fuer Methoden ueber die **Method
Resolution Order (MRO)** nach dem C3-Linearisierungsalgorithmus (von links nach
rechts, abrufbar ueber ``Klasse.__mro__`` oder ``Klasse.mro()``).

Best Practice fuer die Praxis:
- Mehrfachvererbung sparsam und bevorzugt fuer kleine, klar abgegrenzte
  Zusatzklassen (Mixins) nutzen, damit keine schwer nachvollziehbaren
  Namenskonflikte entstehen.

>>> geraet = Multifunktionsgeraet("OfficeJet")
>>> geraet.aktion()
'Drucker-Ausgabe: OfficeJet'
>>> [cls.__name__ for cls in Multifunktionsgeraet.__mro__]
['Multifunktionsgeraet', 'Drucker', 'Scanner', 'object']
"""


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


class Multifunktionsgeraet(Drucker, Scanner):
    """Erbt zuerst von ``Drucker``, dann von ``Scanner``.

    Weil ``Drucker`` in der Klassendefinition links steht, findet Python bei
    ``aktion()`` zuerst ``Drucker.aktion()`` (MRO: links vor rechts).
    """


if __name__ == "__main__":
    mfd = Multifunktionsgeraet("OfficeJet")
    print("aktion():", mfd.aktion())
    print("scanne():", mfd.scanne())
    print("MRO:", [c.__name__ for c in Multifunktionsgeraet.mro()])
