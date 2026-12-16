"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 09 · PRAXISAUFGABE 4
  Globale Funktion lokal überschreiben (LEGB-Prinzip in der Praxis)
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine globale Funktion `gruss()` definieren und innerhalb einer zweiten
     Funktion `outer_gruss()` eine gleichnamige lokale Funktion anlegen.
  2. Beobachten, wie die LEGB-Regel innen die lokale Version vorzieht und
     außen die globale Version vollständig unangetastet lässt.

Aufgabenstellung:
Lege zunächst eine globale Funktion `gruss()` an. Definiere anschließend
innerhalb einer zweiten Funktion (z. B. `outer_gruss()`) eine gleichnamige
lokale Funktion `gruss()`, rufe beide an geeigneten Stellen auf und prüfe,
welche Variante jeweils ausgeführt wird.

Hier siehst du die Sichtbarkeit auf einen Blick:

  Global (G):  def gruss() ──▶ "Hallo aus dem GLOBALEN Namensraum!"
       │
       └── outer_gruss():
             Local (L): def gruss() ──▶ "Hallo aus dem LOKALEN Namensraum..."
             return gruss()         ──▶ findet L vor G!

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Shadowing  │ Das lokale Überdecken (Verschatten) eines äußeren Namens durch
             │ einen gleichnamigen Bezeichner im inneren Namensraum.

  LEGB       │ Suchreihenfolge Local -> Enclosing -> Global -> Built-in.
             │ Weil L vor G steht, gewinnt in `outer_gruss()` die lokale Kopie.

Automatische Beispieltests (Doctests):
>>> gruss()
'Hallo aus dem GLOBALEN Namensraum!'
>>> outer_gruss()
'Hallo aus dem LOKALEN Namensraum von outer_gruss()!'
>>> gruss()
'Hallo aus dem GLOBALEN Namensraum!'
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · GLOBALE FUNKTION AUF DATEIEBENE
# ──────────────────────────────────────────────────────────────────────────────

def gruss() -> str:
    """Globale Version von `gruss()` auf oberster Dateiebene."""
    return "Hallo aus dem GLOBALEN Namensraum!"


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LOKALES ÜBERSCHREIBEN INNERHALB VON `outer_gruss()`
# ──────────────────────────────────────────────────────────────────────────────
#  Sobald `outer_gruss()` beendet ist, verschwindet ihr lokaler Namensraum
#  samt der inneren `gruss()`-Funktion wieder – das globale `gruss()` draußen
#  arbeitet weiter wie zuvor.

def outer_gruss() -> str:
    """Definiert eine eigene lokale `gruss()`-Funktion und ruft sie direkt auf."""

    def gruss() -> str:
        # Überschreibt `gruss` ausschließlich im lokalen Namensraum von `outer_gruss`
        return "Hallo aus dem LOKALEN Namensraum von outer_gruss()!"

    # Hier findet Python zuerst die lokale Funktion (L vor G)
    return gruss()


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 4: Globales vs. lokales gruss() ===")
    print("1. Aufruf global:       ", gruss())
    print("2. Aufruf outer_gruss():", outer_gruss())
    print("3. Aufruf global danach:", gruss())


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Funktionsnamen sind normale Bindungen im Namensraum:
#     Auch Funktionen unterliegen der LEGB-Regel. Eine innere `def gruss()`
#     bindet den Namen nur im lokalen Scope von `outer_gruss()`.
#
#  2. Kein dauerhaftes Überschreiben außen:
#     Lokales Shadowing verändert die gleichnamige globale Funktion nicht –
#     nach Rückkehr aus `outer_gruss()` gilt sofort wieder das globale `gruss()`.
#
# ══════════════════════════════════════════════════════════════════════════════
