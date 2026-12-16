"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 12 · PRAXIS AUFGABE 1
  Geometrische Formen polymorph zeichnen – ohne eine einzige if/elif-Kette
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine gemeinsame Basisklasse Form mit der Schnittstelle zeichnen() anlegen.
  2. Drei Unterklassen (Kreis, Dreieck, Rechteck) ableiten, die zeichnen()
     jeweils mit eigener Darstellung überschreiben (Override).
  3. Über die freie Funktion zeichne_alle() erleben, wie Python zur Laufzeit
     automatisch die richtige Methode jedes Objekts aufruft (Polymorphie).

Stell dir ein Zeichenprogramm oder einen PDF-Export vor: Alle Elemente liegen
in derselben Liste, und der Export ruft auf jedem einfach form.zeichnen() auf:

                    ┌───────────────────────┐
                    │     Form (Basis)      │
                    │     zeichnen()        │
                    └───────────┬───────────┘
              ┌─────────────────┼─────────────────┐
              v                 v                 v
       ┌─────────────┐   ┌─────────────┐   ┌─────────────┐
       │   Kreis     │   │   Dreieck   │   │  Rechteck   │
       │  "◯ Kreis"  │   │ "△ Dreieck" │   │"▭ Rechteck" │
       └─────────────┘   └─────────────┘   └─────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Override       │ Methodenüberschreibung: Eine Unterklasse definiert dieselbe
                 │ Methode zeichnen() neu und ersetzt das Standardverhalten.

  Polymorphie    │ Einheitlicher Aufruf (form.zeichnen()) auf Objekten
                 │ verschiedener Unterklassen mit jeweils eigener Ausgabe.

  list[Form]     │ Typ-Hinweis: Eine Liste, die Objekte vom Typ Form oder jeder
                 │ beliebigen Unterklasse von Form aufnehmen darf.

Automatische Beispieltests (Doctests):
>>> zeichne_alle([Kreis(), Dreieck(), Rechteck()], mit_ausgabe=False)
['◯ Kreis', '△ Dreieck', '▭ Rechteck']
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · BASISKLASSE "Form" UND IHRE DREI SPEZIALISIERTEN UNTERKLASSEN
# ──────────────────────────────────────────────────────────────────────────────

class Form:
    """Basisklasse für geometrische Formen."""

    def zeichnen(self) -> str:
        """Platzhalter-Methode, die in jeder Unterklasse überschrieben wird."""
        return "Unbekannte Form"


class Kreis(Form):
    """Unterklasse für einen Kreis (Methodenüberschreibung von ``zeichnen``)."""

    def zeichnen(self) -> str:
        return "◯ Kreis"


class Dreieck(Form):
    """Unterklasse für ein Dreieck."""

    def zeichnen(self) -> str:
        return "△ Dreieck"


class Rechteck(Form):
    """Unterklasse für ein Rechteck."""

    def zeichnen(self) -> str:
        return "▭ Rechteck"


# ──────────────────────────────────────────────────────────────────────────────
#  2 · POLYMORPHE VERARBEITUNG IN EINER FREIEN FUNKTION
# ──────────────────────────────────────────────────────────────────────────────
#  Wir laufen einfach durch die Liste und rufen form.zeichnen() auf. Selbst
#  wenn später ein Stern oder Sechseck dazukommt, bleibt diese Funktion
#  komplett unverändert!

def zeichne_alle(formen: list[Form], mit_ausgabe: bool = True) -> list[str]:
    """Ruft polymorph ``zeichnen()`` auf jedem Objekt in ``formen`` auf."""
    darstellungen: list[str] = []

    for form in formen:
        text = form.zeichnen()
        darstellungen.append(text)
        if mit_ausgabe:
            print(text)

    return darstellungen


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-AUSGABE IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    zeichne_alle([Kreis(), Dreieck(), Rechteck()])


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Erweiterbarkeit durch Polymorphie:
#     Neue Unterklassen (z. B. Ellipse) lassen sich ergänzen, ohne die
#     verarbeitende Funktion zeichne_alle() um weitere if/elif-Zweige zu ändern.
#
#  2. Rückgabewerte statt reiner Konsolenausgaben:
#     Methoden geben Texte als str zurück, sodass Ergebnisse sowohl angezeigt
#     als auch automatisiert per Doctest geprüft werden können.
#
# ══════════════════════════════════════════════════════════════════════════════
