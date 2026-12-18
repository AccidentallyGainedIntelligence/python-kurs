"""Kapitel 15 · Theorie 1 (A) – Refactoring, PEP-8-Tools und Kontextmanager.

>>> berechne_brutto_umsatz(4, 25.0)
119.0
>>> durchschnitt_positiver_werte([12.5, -4.0, 7.5, 0.0, 20.0])
13.33
>>> schreibe_und_lies_bericht("Zeile 1\\nZeile 2")
['Zeile 1', 'Zeile 2']
"""

from pathlib import Path
import tempfile

MWST_SATZ = 0.19


def berechne_brutto_umsatz(anzahl: int, stueckpreis: float) -> float:
    """Berechnet den Bruttoumsatz inklusive 19 Prozent Mehrwertsteuer."""
    netto = anzahl * stueckpreis
    return round(netto * (1.0 + MWST_SATZ), 2)


def durchschnitt_positiver_werte(preise: list[float]) -> float:
    """KISS-Beispiel: Mittelwert aller positiven Preise (0.0 wenn leer)."""
    positive = [p for p in preise if p > 0]
    if not positive:
        return 0.0
    return round(sum(positive) / len(positive), 2)


def schreibe_und_lies_bericht(inhalt: str) -> list[str]:
    """Zeigt Refactoring auf with open(...) fuer sicheres Dateischliessen."""
    with tempfile.TemporaryDirectory() as tmp_ordner:
        ziel = Path(tmp_ordner) / "bericht.txt"
        with ziel.open("w", encoding="utf-8") as datei:
            datei.write(inhalt)
        with ziel.open("r", encoding="utf-8") as datei:
            return datei.read().splitlines()


if __name__ == "__main__":
    print("Brutto (4 x 25 EUR):", berechne_brutto_umsatz(4, 25.0))
    print("Schnitt positiv:", durchschnitt_positiver_werte([12.5, -4.0, 7.5]))
    print("Berichtzeilen:", schreibe_und_lies_bericht("Start\nFertig"))
