r"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 11 · PRAXIS AUFGABE 7
  Online-Shop im Kleinen: Produkt und Warenkorb mit +-Operator verbinden
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Artikeldaten (Produkt) und Einkaufssammlung (Warenkorb) sauber in zwei
     getrennte Fachklassen aufteilen.
  2. Mit __add__ den Plus-Operator so überladen, dass wir Artikel bequem
     hintereinander in den Korb legen können (korb = korb + p1 + p2).
  3. Gesamtpreis berechnen, Artikel per Name entfernen und eine ordentliche
     Kassenbon-Übersicht ausgeben.

Stell dir den Einkauf in einem Webshop vor: Der Warenkorb sammelt beliebige
Produkt-Objekte und summiert ihre Preise auf Knopfdruck:

  korb = Warenkorb() + Kaffee (4.80) + Hafermilch (1.95) + Banane (1.15)
                          │
                          v  korb.entfernen("Hafermilch")
                     ┌──────────────────────────┐
                     │ Kaffee – 4.80 EUR        │
                     │ Banane – 1.15 EUR        │
                     │ Gesamtpreis: 5.95 EUR    │
                     └──────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  __add__        │ Dunder-Methode für "+"; weil wir self zurückgeben, lassen
                 │ sich mehrere Produkte direkt verketten (korb + p1 + p2).

  NotImplemented │ Rückgabewert, wenn jemand etwas anderes als ein Produkt
                 │ zum Warenkorb addieren möchte (z. B. korb + 42).

  "\n".join(...) │ Verbindet eine Liste einzelner Textzeilen sauber mit
                 │ Zeilenumbrüchen zu einem mehrzeiligen Gesamttext.

Automatische Beispieltests (Doctests):
>>> p1 = Produkt("Kaffee", 4.80)
>>> p2 = Produkt("Hafermilch", 1.95)
>>> p3 = Produkt("Banane", 1.15)
>>> korb = Warenkorb()
>>> korb = korb + p1 + p2 + p3
>>> korb.gesamtpreis()
7.9
>>> korb.entfernen("Hafermilch")
True
>>> korb.gesamtpreis()
5.95
>>> korb.entfernen("Tee")
False
>>> korb.anzeigen()
'Kaffee – 4.80 EUR\nBanane – 1.15 EUR\nGesamtpreis: 5.95 EUR'
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · FACHKLASSE 1: EIN EINZELNES PRODUKT MIT NAME UND PREIS
# ──────────────────────────────────────────────────────────────────────────────

class Produkt:
    """Stellt einen einzelnen Artikel mit Name und Preis dar."""

    def __init__(self, name: str, preis: float) -> None:
        if preis < 0:
            raise ValueError("Der Preis eines Produkts darf nicht negativ sein.")
        self.name: str = name
        self.preis: float = float(preis)

    def __str__(self) -> str:
        """Lesbare Darstellung einer Produktzeile (z. B. ``Kaffee – 4.80 EUR``)."""
        return f"{self.name} – {self.preis:.2f} EUR"


# ──────────────────────────────────────────────────────────────────────────────
#  2 · FACHKLASSE 2: DER WARENKORB MIT + , SUMME, ENTFERNEN UND ANZEIGE
# ──────────────────────────────────────────────────────────────────────────────
#  Der Warenkorb speichert seine Artikel als eigene Instanzliste. Über __add__
#  hängt er ein Produkt an und gibt self zurück, damit Verkettungen funktionieren.

class Warenkorb:
    """Sammelt ``Produkt``-Objekte und bietet Summe, Entfernen und Übersicht."""

    def __init__(self) -> None:
        self.produkte: list[Produkt] = []

    def __add__(self, other: object) -> "Warenkorb":
        """Fügt ein ``Produkt`` per ``warenkorb + produkt`` hinzu und gibt ``self`` zurück."""
        if not isinstance(other, Produkt):
            return NotImplemented
        self.produkte.append(other)
        return self

    def gesamtpreis(self) -> float:
        """Berechnet die gerundete Gesamtsumme aller enthaltenen Produkte in EUR."""
        return round(sum(produkt.preis for produkt in self.produkte), 2)

    def entfernen(self, produktname: str) -> bool:
        """Entfernt alle Produkte mit dem Namen ``produktname`` aus dem Warenkorb."""
        vorher = len(self.produkte)
        self.produkte = [p for p in self.produkte if p.name != produktname]
        return len(self.produkte) < vorher

    def anzeigen(self) -> str:
        """Gibt alle Produkte zeilenweise plus den Gesamtpreis als Text zurück."""
        if not self.produkte:
            return "Warenkorb ist leer.\nGesamtpreis: 0.00 EUR"

        zeilen = [str(produkt) for produkt in self.produkte]
        zeilen.append(f"Gesamtpreis: {self.gesamtpreis():.2f} EUR")
        return "\n".join(zeilen)

    def __str__(self) -> str:
        return self.anzeigen()


# ──────────────────────────────────────────────────────────────────────────────
#  3 · EINKAUFS-TESTLAUF IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    kaffee = Produkt("Kaffee", 4.80)
    hafermilch = Produkt("Hafermilch", 1.95)
    banane = Produkt("Banane", 1.15)

    warenkorb = Warenkorb()
    warenkorb = warenkorb + kaffee + hafermilch + banane
    print("--- Warenkorb nach dem Hinzufügen ---")
    print(warenkorb.anzeigen())

    warenkorb.entfernen("Hafermilch")
    print("\n--- Warenkorb nach Entfernen von 'Hafermilch' ---")
    print(warenkorb.anzeigen())


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Klare Aufgabentrennung zwischen Klassen:
#     Produkt kapselt ausschließlich die Stammdaten eines Artikels; Warenkorb
#     übernimmt Sammlung, Summenbildung und Entfernen per Komposition.
#
#  2. Verkettbare Operatorenüberladung:
#     Gibt Warenkorb.__add__ das Objekt self zurück, lassen sich mehrere
#     Additionen nahtlos verketten (korb = korb + p1 + p2 + p3).
#
# ══════════════════════════════════════════════════════════════════════════════
