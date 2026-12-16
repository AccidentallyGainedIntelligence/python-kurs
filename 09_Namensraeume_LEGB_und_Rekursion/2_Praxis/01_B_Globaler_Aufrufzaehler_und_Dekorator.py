"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 09 · PRAXISAUFGABE 1
  Globaler Aufrufzähler `count` – elegant gelöst mit einem Dekorator
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Einen globalen Zähler `count = 0` auf Dateiebene anlegen und per `global`
     bei jedem Funktionsaufruf erhöhen.
  2. Verstehen, wie ein Python-Dekorator (`@zaehle_aufruf`) wie eine Hülle um
     bestehende Funktionen gelegt wird.
  3. Die Funktion `functools.wraps` kennenlernen, die Metadaten wie Namen und
     Docstring der ursprünglichen Funktion bewahrt.

Aufgabenstellung:
Lege im globalen Namensraum eine Zählvariable `count = 0` an. Jeder Aufruf
einer selbst definierten Funktion in dieser Datei soll `count` automatisch um
1 hochzählen; am Ende wird der Gesamtwert ausgegeben.
Optional (Zusatz): Löse das Zählen elegant über einen Python-Dekorator.

So arbeitet unsere Dekorator-Hülle bei jedem Funktionsaufruf:

  begruesse("Lina")
        │
        ▼
  ┌─────────────────────────────────┐
  │ huellfunktion(*args, **kwargs): │
  │   1. count += 1                 │
  │   2. return func(*args, **kwargs)
  └─────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Dekorator  │ Eine Funktion, die eine andere Funktion entgegennimmt und eine
             │ erweiterte Hüll-Funktion zurückgibt (`@zaehle_aufruf`).

  @wraps     │ Hilfsdekorator aus `functools`, damit `begruesse.__name__`
             │ weiter `"begruesse"` bleibt statt `"huellfunktion"`.

  *args /    │ Leiten beliebige positionelle und benannte Argumente unverändert
  **kwargs   │ an die eingehüllte Funktion `func` weiter.

Automatische Beispieltests (Doctests):
>>> count = 0
>>> begruesse("Lina")
'Hallo Lina!'
>>> verdopple(11)
22
>>> hole_count() >= 2
True
"""

from functools import wraps

# Globaler Zähler im obersten Namensraum dieser Datei
count = 0


# ──────────────────────────────────────────────────────────────────────────────
#  1 · DER DEKORATOR `zaehle_aufruf`
# ──────────────────────────────────────────────────────────────────────────────
#  Unsere Hüllfunktion akzeptiert beliebige Argumente (`*args, **kwargs`),
#  erhöht den globalen Zähler `count` um 1 und ruft danach `func` auf.

def zaehle_aufruf(func):
    """Dekorator, der bei jedem Aufruf der dekorierten Funktion `count` um 1 erhöht."""

    @wraps(func)
    def huellfunktion(*args, **kwargs):
        global count
        count += 1
        return func(*args, **kwargs)

    return huellfunktion


def hole_count() -> int:
    """Liest den aktuellen Stand des globalen Aufrufzählers aus."""
    return count


# ──────────────────────────────────────────────────────────────────────────────
#  2 · DEKORIERTE BEISPIEL-FUNKTIONEN
# ──────────────────────────────────────────────────────────────────────────────
#  Durch `@zaehle_aufruf` direkt über der Funktionsdefinition zählt Python
#  jeden Aufruf von `begruesse` und `verdopple` automatisch mit.

@zaehle_aufruf
def begruesse(name: str) -> str:
    """Beispiel-Funktion 1 mit automatischer Aufrufzählung."""
    return f"Hallo {name}!"


@zaehle_aufruf
def verdopple(zahl: int) -> int:
    """Beispiel-Funktion 2 mit automatischer Aufrufzählung."""
    return zahl * 2


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    # Frischer Durchlauf für klare Konsolenausgabe
    count = 0
    print(begruesse("Lina"))
    print("Doppelt von 19:", verdopple(19))
    print("Gesamtanzahl selbst definierter Funktionsaufrufe (count):", count)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Funktionsweise eines Dekorators:
#     `@zaehle_aufruf` vor `def f():` entspricht exakt `f = zaehle_aufruf(f)`.
#     Der Dekorator umschließt die Funktion mit Zusatzverhalten.
#
#  2. Universelle Weiterleitung mit `*args, **kwargs`:
#     Damit ein Dekorator für Funktionen mit beliebigen Parametern funktioniert,
#     nimmt die Hüllfunktion `(*args, **kwargs)` an und reicht sie 1:1 weiter.
#
# ══════════════════════════════════════════════════════════════════════════════
