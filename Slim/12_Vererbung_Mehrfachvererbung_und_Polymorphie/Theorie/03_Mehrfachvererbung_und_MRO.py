"""Kapitel 12 – Theorie 3: Mehrfachvererbung und Method Resolution Order (MRO). (Slim)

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
