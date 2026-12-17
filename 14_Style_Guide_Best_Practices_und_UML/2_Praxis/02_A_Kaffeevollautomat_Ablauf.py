"""Kapitel 14 · Praxis Aufgabe 2 (A) – Zustandsautomat für einen Kaffeevollautomaten.

Aufgabenstellung:
Setze Szenario 2 als Klasse ``Kaffeevollautomat`` mit den Zuständen
``"BEREIT"``, ``"BRUEHT"`` und ``"NACHFUELLEN"`` um. Prüfe Wasser (ml) und
Bohnen (g), brühe eine Tasse, melde fehlende Ressourcen und unterstütze
``nachfuellen(wasser_ml, bohnen_g)``.

>>> maschine = Kaffeevollautomat(wasser_ml=200, bohnen_g=24)
>>> maschine.zustand
'BEREIT'
>>> maschine.tasse_bruehen()
'Kaffee fertig'
>>> (maschine.wasser_ml, maschine.bohnen_g, maschine.gebruehte_tassen)
(50, 12, 1)
>>> maschine.zustand
'NACHFUELLEN'
>>> "BRUEHT" in maschine.verlauf
True
>>> maschine.tasse_bruehen()
'Nachfüllen nötig: Wasser'
>>> maschine.nachfuellen(wasser_ml=300, bohnen_g=0)
'BEREIT'
>>> maschine.tasse_bruehen()
'Kaffee fertig'
>>> maschine.fehlende_ressourcen()
['Bohnen']
"""


class Kaffeevollautomat:
    """Bildet Ablauf und Vorratsprüfung eines Kaffeevollautomaten ab."""

    BEREIT = "BEREIT"
    BRUEHT = "BRUEHT"
    NACHFUELLEN = "NACHFUELLEN"

    WASSER_PRO_TASSE_ML = 150
    BOHNEN_PRO_TASSE_G = 12

    def __init__(self, wasser_ml: int = 300, bohnen_g: int = 36) -> None:
        """Initialisiert Vorräte und berechnet direkt den passenden Startzustand."""
        if wasser_ml < 0 or bohnen_g < 0:
            raise ValueError("Wasser- und Bohnenmengen dürfen nicht negativ sein.")

        self.wasser_ml: int = wasser_ml
        self.bohnen_g: int = bohnen_g
        self.gebruehte_tassen: int = 0
        self.zustand: str = self.BEREIT
        self.verlauf: list[str] = []
        self._aktualisiere_bereitschaft()

    def _setze_zustand(self, neuer_zustand: str) -> None:
        """Speichert einen neuen Zustand und protokolliert ihn im Verlauf."""
        self.zustand = neuer_zustand
        self.verlauf.append(neuer_zustand)

    def fehlende_ressourcen(self) -> list[str]:
        """Liefert alle Ressourcen, die unter dem Bedarf für eine Tasse liegen."""
        fehlend: list[str] = []
        if self.wasser_ml < self.WASSER_PRO_TASSE_ML:
            fehlend.append("Wasser")
        if self.bohnen_g < self.BOHNEN_PRO_TASSE_G:
            fehlend.append("Bohnen")
        return fehlend

    def _aktualisiere_bereitschaft(self) -> str:
        """Setzt den Zustand abhängig vom Vorrat auf ``BEREIT`` oder ``NACHFUELLEN``."""
        ziel = self.NACHFUELLEN if self.fehlende_ressourcen() else self.BEREIT
        self._setze_zustand(ziel)
        return self.zustand

    def tasse_bruehen(self) -> str:
        """Prüft Vorräte, durchläuft ``BRUEHT`` und gibt eine Statusmeldung zurück."""
        fehlend = self.fehlende_ressourcen()
        if fehlend:
            self._setze_zustand(self.NACHFUELLEN)
            return f"Nachfüllen nötig: {', '.join(fehlend)}"

        # Übergang in BRUEHT: aufheizen, mahlen, brühen und Verbrauch abziehen
        self._setze_zustand(self.BRUEHT)
        self.wasser_ml -= self.WASSER_PRO_TASSE_ML
        self.bohnen_g -= self.BOHNEN_PRO_TASSE_G
        self.gebruehte_tassen += 1

        # Danach sofort prüfen, ob der Restvorrat noch für eine weitere Tasse reicht
        self._aktualisiere_bereitschaft()
        return "Kaffee fertig"

    def nachfuellen(self, wasser_ml: int = 0, bohnen_g: int = 0) -> str:
        """Füllt Wasser und/oder Bohnen auf und liefert den neuen Zustand."""
        if wasser_ml < 0 or bohnen_g < 0:
            raise ValueError("Nachfüllmengen dürfen nicht negativ sein.")

        self.wasser_ml += wasser_ml
        self.bohnen_g += bohnen_g
        return self._aktualisiere_bereitschaft()


if __name__ == "__main__":
    automat = Kaffeevollautomat(wasser_ml=200, bohnen_g=24)
    print("Startzustand:   ", automat.zustand)
    print("1. Bezug:       ", automat.tasse_bruehen(), "| Zustand:", automat.zustand)
    print("2. Bezug:       ", automat.tasse_bruehen(), "| Fehlend:", automat.fehlende_ressourcen())
    print("Nachfüllen:     ", automat.nachfuellen(wasser_ml=300, bohnen_g=12))
    print("3. Bezug:       ", automat.tasse_bruehen(), "| Tassen:", automat.gebruehte_tassen)
    print("Zustandsverlauf:", automat.verlauf)
