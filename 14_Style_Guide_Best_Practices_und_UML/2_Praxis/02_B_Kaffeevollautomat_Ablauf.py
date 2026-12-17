"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 14 · PRAXIS AUFGABE 2
  Ablauf und Zustände eines Kaffeevollautomaten sauber modellieren
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Aktivitäts- und Zustandsdiagramm aus Szenario 2 in einer übersichtlichen
     Klasse ``Kaffeevollautomat`` vereinen.
  2. Ressourcenprüfungen (Wasser in ml, Bohnen in g) in einer eigenen
     Hilfsmethode kapseln, statt dieselbe ``if``-Bedingung mehrfach zu kopieren.
  3. Nachvollziehen, wie auch kurze Zwischenzustände (``BRUEHT``) über eine
     Verlaufsliste überprüfbar bleiben.

AUFGABENSTELLUNG:
  Implementiere eine Klasse ``Kaffeevollautomat`` mit den Zuständen
  ``"BEREIT"``, ``"BRUEHT"`` und ``"NACHFUELLEN"``.
  - Eine Tasse verbraucht 150 ml Wasser und 12 g Bohnen.
  - ``fehlende_ressourcen() -> list[str]`` meldet präzise, ob ``"Wasser"``
    und/oder ``"Bohnen"`` fehlen.
  - ``tasse_bruehen() -> str`` prüft zuerst die Vorräte, durchläuft bei
    ausreichendem Vorrat den Zustand ``"BRUEHT"``, zieht den Verbrauch ab und
    stellt danach automatisch ``"BEREIT"`` oder ``"NACHFUELLEN"`` ein.
  - ``nachfuellen(wasser_ml, bohnen_g) -> str`` füllt die Tanks auf und
    wechselt zurück in ``"BEREIT"``, sobald beide Mindestmengen erreicht sind.

Stell dir vor, wir stehen morgens vor dem Kaffeevollautomaten. Die Maschine
durchläuft genau denselben Kreis wie in unserem UML-Zustandsdiagramm:

  ┌──────────┐  tasse_bruehen() [Vorrat ok]   ┌──────────┐
  │  BEREIT  │ ─────────────────────────────▶ │  BRUEHT  │
  └────▲─────┘ ◀───────────────────────────── └────┬─────┘
       │        fertig [Restvorrat ok]             │
       │                                           │ fertig [Rest zu knapp]
       │ nachfuellen() [genug Wasser & Bohnen]     ▼
       │                                    ┌───────────────┐
       └─────────────────────────────────── │  NACHFUELLEN  │
                                            └───────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  DRY-Prinzip      │ „Don't Repeat Yourself“ – die Vorratsprüfung schreiben wir
                   │ einmal zentral in ``fehlende_ressourcen()`` und nutzen sie
                   │ beim Start, beim Brühen und beim Nachfüllen wieder.

  ValueError       │ Standard-Ausnahme in Python für ungültige Eingabewerte
                   │ (zum Beispiel negative Wassermengen).

  Interne Methode  │ Eine Hilfsmethode mit führendem Unterstrich wie
                   │ ``_setze_zustand()``, die nur innerhalb der Klasse gedacht
                   │ ist, um den Code sauber zu strukturieren.

  Zustandsverlauf  │ Eine Liste ``self.verlauf``, die jeden Zustandswechsel
                   │ mitschreibt – so können Tests auch den Zwischenzustand
                   │ ``BRUEHT`` sicher nachweisen.

Automatische Beispieltests (Doctests):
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


# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR DEFINIEREN DIE KLASSE, IHRE ZUSTÄNDE UND VERBRAUCHS-KONSTANTEN
# ──────────────────────────────────────────────────────────────────────────────
#  Alle festen Werte (Zustandsnamen und Verbrauch pro Tasse) stehen gesammelt
#  oben in der Klasse. Möchten wir später größere Tassen einstellen, ändern wir
#  nur eine einzige Zahl.

class Kaffeevollautomat:
    """Bildet Ablauf und Vorratsprüfung eines Kaffeevollautomaten ab."""

    BEREIT = "BEREIT"
    BRUEHT = "BRUEHT"
    NACHFUELLEN = "NACHFUELLEN"

    WASSER_PRO_TASSE_ML = 150
    BOHNEN_PRO_TASSE_G = 12

    # ──────────────────────────────────────────────────────────────────────────
    #  2 · KONSTRUKTOR: VORRÄTE PRÜFEN UND STARTZUSTAND BESTIMMEN
    # ──────────────────────────────────────────────────────────────────────────
    #  Negative Füllmengen sind physikalisch unmöglich – deshalb wehren wir sie
    #  sofort mit einem klaren ValueError ab. Danach legt unsere Hilfsmethode
    #  fest, ob der Automat schon einsatzbereit ist oder Nachfüllbedarf meldet.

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

    # ──────────────────────────────────────────────────────────────────────────
    #  3 · HILFSMETHODEN: ZUSTAND PROTOKOLLIEREN UND VORRAT PRÜFEN
    # ──────────────────────────────────────────────────────────────────────────
    #  Jede Zustandsänderung läuft durch ``_setze_zustand()``. Dadurch bleibt
    #  der Verlauf lückenlos nachvollziehbar und leicht prüfbar.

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

    # ──────────────────────────────────────────────────────────────────────────
    #  4 · HAUPTABLAUF: TASSE BRÜHEN (INKLUSIVE ZWISCHENZUSTAND BRUEHT)
    # ──────────────────────────────────────────────────────────────────────────
    #  Hier bildet der Code direkt das Aktivitäts- und Zustandsdiagramm ab:
    #  1. Vorrat prüfen – bei Mangel sofort klar melden, was fehlt.
    #  2. In den Zustand ``BRUEHT`` wechseln und die Ressourcen verbrauchen.
    #  3. Am Ende sofort entscheiden, ob die Maschine ``BEREIT`` bleibt oder
    #     direkt ``NACHFUELLEN`` anzeigt.

    def tasse_bruehen(self) -> str:
        """Prüft Vorräte, durchläuft ``BRUEHT`` und gibt eine Statusmeldung zurück."""
        fehlend = self.fehlende_ressourcen()
        if fehlend:
            self._setze_zustand(self.NACHFUELLEN)
            return f"Nachfüllen nötig: {', '.join(fehlend)}"

        self._setze_zustand(self.BRUEHT)
        self.wasser_ml -= self.WASSER_PRO_TASSE_ML
        self.bohnen_g -= self.BOHNEN_PRO_TASSE_G
        self.gebruehte_tassen += 1

        self._aktualisiere_bereitschaft()
        return "Kaffee fertig"

    # ──────────────────────────────────────────────────────────────────────────
    #  5 · WARTUNG: WASSER UND BOHNEN NACHFÜLLEN
    # ──────────────────────────────────────────────────────────────────────────
    #  Reicht nach dem Nachfüllen noch immer eine Ressource nicht aus (etwa
    #  Wasser aufgefüllt, aber Bohnen vergessen), bleibt der Zustand sauber auf
    #  ``NACHFUELLEN`` stehen.

    def nachfuellen(self, wasser_ml: int = 0, bohnen_g: int = 0) -> str:
        """Füllt Wasser und/oder Bohnen auf und liefert den neuen Zustand."""
        if wasser_ml < 0 or bohnen_g < 0:
            raise ValueError("Nachfüllmengen dürfen nicht negativ sein.")

        self.wasser_ml += wasser_ml
        self.bohnen_g += bohnen_g
        return self._aktualisiere_bereitschaft()


# ──────────────────────────────────────────────────────────────────────────────
#  6 · LIVE-DURCHLAUF IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    automat = Kaffeevollautomat(wasser_ml=200, bohnen_g=24)
    print("Startzustand:   ", automat.zustand)
    print("1. Bezug:       ", automat.tasse_bruehen(), "| Zustand:", automat.zustand)
    print("2. Bezug:       ", automat.tasse_bruehen(), "| Fehlend:", automat.fehlende_ressourcen())
    print("Nachfüllen:     ", automat.nachfuellen(wasser_ml=300, bohnen_g=12))
    print("3. Bezug:       ", automat.tasse_bruehen(), "| Tassen:", automat.gebruehte_tassen)
    print("Zustandsverlauf:", automat.verlauf)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. DRY-Prinzip (Wiederholungen vermeiden):
#     Die Prüfbedingung für Wasser und Bohnen existiert an genau einer Stelle
#     (``fehlende_ressourcen()``), sodass alle Methoden immer identisch prüfen.
#
#  2. Defensive Eingabeprüfung mit ValueError:
#     Ungültige Übergabeparameter wie negative Füllmengen werden direkt am
#     Methodeneingang abgefangen, bevor sie den Objektzustand beschädigen.
#
#  3. Nachvollziehbare Zwischenzustände:
#     Selbst sehr kurze Arbeitszustände wie ``BRUEHT`` lassen sich über eine
#     Protokoll-Liste dokumentieren und per Doctest automatisiert prüfen.
#
# ══════════════════════════════════════════════════════════════════════════════
