"""Kapitel 12 · Theorie 3 (A) – Mehrfachvererbung und Method Resolution Order (MRO).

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


# MRO sucht von links nach rechts: erst Multifunktionsgeraet, dann Drucker, dann Scanner
class Multifunktionsgeraet(Drucker, Scanner):
    """Erbt zuerst von ``Drucker``, dann von ``Scanner``."""


if __name__ == "__main__":
    mfd = Multifunktionsgeraet("OfficeJet")
    print("aktion():", mfd.aktion())
    print("scanne():", mfd.scanne())
    print("MRO:", [c.__name__ for c in Multifunktionsgeraet.mro()])
