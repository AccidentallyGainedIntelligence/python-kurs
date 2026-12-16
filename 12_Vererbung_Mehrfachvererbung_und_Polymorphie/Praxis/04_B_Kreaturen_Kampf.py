"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 12 · PRAXIS AUFGABE 4
  Rundenbasierte Kampfsimulation: Eine Basisklasse, vier Kreaturen-Typen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die gesamte Kampf- und Lebenslogik einmalig in der Basisklasse Kreatur
     unterbringen.
  2. Vier schlanke Unterklassen (Drache, Goblin, Elf, Zauberer) ableiten, die
     lediglich ihre eigenen Kampfwerte über super().__init__() setzen.
  3. Eine polymorphe Kampf-Funktion schreiben, die zwei beliebige Kreaturen
     abwechselnd antreten lässt – ohne Endlosschleifen-Gefahr.

Weil alle vier Figurentypen von Kreatur erben, funktioniert simuliere_kampf()
mit jeder beliebigen Paarung – und selbst neue Figuren passen sofort hinein:

                    ┌──────────────────────────────────┐
                    │       Kreatur (Basisklasse)      │
                    │  ist_lebendig() / angreifen()    │
                    └────────────────┬─────────────────┘
          ┌──────────────┬───────────┴──────────┬──────────────┐
          v              v                      v              v
     ┌─────────┐    ┌─────────┐            ┌─────────┐   ┌──────────┐
     │ Drache  │    │ Goblin  │            │   Elf   │   │ Zauberer │
     │ 170 LP  │    │  65 LP  │            │ 100 LP  │   │   85 LP  │
     └─────────┘    └─────────┘            └─────────┘   └──────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  max(1, ...)    │ Garantiert mindestens 1 Schaden pro Treffer, damit zwei
                 │ stark gepanzerte Kreaturen nicht in einer Endlosschleife
                 │ ewig mit 0 Schaden aufeinander einschlagen.

  Tupel-Tausch   │ "angreifer, verteidiger = verteidiger, angreifer" tauscht
                 │ beide Rollen in einer einzigen Zeile ohne Hilfsvariable.

  Forward Ref.   │ "Kreatur" in Anführungszeichen bei ziel: "Kreatur", weil
                 │ Python die Klasse Kreatur in dieser Zeile erst einliest.

Automatische Beispieltests (Doctests):
>>> drache = Drache("Pyra")
>>> goblin = Goblin("Grok")
>>> gewinner = simuliere_kampf(drache, goblin, mit_ausgabe=False)
>>> gewinner.name
'Pyra'
>>> goblin.ist_lebendig()
False
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · DIE GEMEINSAME BASISKLASSE "Kreatur"
# ──────────────────────────────────────────────────────────────────────────────

class Kreatur:
    """Basisklasse für alle kämpfenden Kreaturen."""

    def __init__(self, name: str, leben: int, angriff: int, verteidigung: int) -> None:
        self.name = name
        self.leben = leben
        self.angriff = angriff
        self.verteidigung = verteidigung

    def ist_lebendig(self) -> bool:
        """Prüft, ob die Kreatur noch mehr als 0 Lebenspunkte besitzt."""
        return self.leben > 0

    def angreifen(self, ziel: "Kreatur") -> int:
        """Berechnet den effektiven Schaden (mindestens 1) und zieht ihn ab."""
        schaden = max(1, self.angriff - ziel.verteidigung)
        ziel.leben = max(0, ziel.leben - schaden)
        return schaden


# ──────────────────────────────────────────────────────────────────────────────
#  2 · VIER SCHLANKE UNTERKLASSEN MIT EIGENEN KAMPFWERTEN
# ──────────────────────────────────────────────────────────────────────────────

class Drache(Kreatur):
    """Sehr hohe Lebenspunkte und starker Angriff."""

    def __init__(self, name: str = "Drache") -> None:
        super().__init__(name, leben=170, angriff=30, verteidigung=11)


class Goblin(Kreatur):
    """Geringere Lebenspunkte, aber wendiger Schnellangriff."""

    def __init__(self, name: str = "Goblin") -> None:
        super().__init__(name, leben=65, angriff=15, verteidigung=4)


class Elf(Kreatur):
    """Ausgewogene Werte mit solider Verteidigung."""

    def __init__(self, name: str = "Elf") -> None:
        super().__init__(name, leben=100, angriff=21, verteidigung=8)


class Zauberer(Kreatur):
    """Hoher Angriff bei niedriger Verteidigung."""

    def __init__(self, name: str = "Zauberer") -> None:
        super().__init__(name, leben=85, angriff=27, verteidigung=5)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · POLYMORPHE RUNDEN-SIMULATION UND LIVE-KAMPF
# ──────────────────────────────────────────────────────────────────────────────

def simuliere_kampf(k1: Kreatur, k2: Kreatur, mit_ausgabe: bool = True) -> Kreatur:
    """Lässt zwei Kreaturen abwechselnd kämpfen, bis eine 0 Leben erreicht."""
    runde = 1
    angreifer, verteidiger = k1, k2

    while k1.ist_lebendig() and k2.ist_lebendig():
        schaden = angreifer.angreifen(verteidiger)
        if mit_ausgabe:
            print(
                f"Runde {runde}: {angreifer.name} trifft {verteidiger.name} "
                f"fuer {schaden} Schaden (Restleben: {verteidiger.leben})."
            )
        angreifer, verteidiger = verteidiger, angreifer
        runde += 1

    sieger = k1 if k1.ist_lebendig() else k2
    if mit_ausgabe:
        print(f"Sieger: {sieger.name} mit {sieger.leben} verbleibenden Lebenspunkten.")
    return sieger


if __name__ == "__main__":
    simuliere_kampf(Elf("Sylva"), Zauberer("Orin"))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Zentrale Logik in der Basisklasse:
#     Methoden wie ist_lebendig() und angreifen() stehen einmalig in Kreatur;
#     die Unterklassen spezialisieren nur ihre Startattribute über super().
#
#  2. Terminierung von while-Schleifen absichern:
#     Durch max(1, angriff - verteidigung) sinken die Lebenspunkte in jeder
#     Runde garantiert, sodass der Kampf immer nach endlich vielen Runden endet.
#
# ══════════════════════════════════════════════════════════════════════════════
