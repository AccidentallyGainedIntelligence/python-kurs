"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 12 · THEORIE 4
  Polymorphie: Gleicher Methodenname, klassenspezifisches Verhalten
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie Polymorphie (Vielgestaltigkeit) es erlaubt, verschiedene
     Objekte über genau denselben Methodenaufruf einheitlich anzusprechen.
  2. Methodenüberschreibung (Override) in Unterklassen sauber umsetzen.
  3. Wissen, warum Python klassisches Überladen (Overload) durch optionale
     Standard-Übergabeparameter (wie c: int = 0) löst.

Stell dir vor, wir laufen durch eine Liste aus Autos und Fahrrädern und rufen
auf jedem Element schlicht fahrzeug.geraeusch() auf – ohne ein einziges
if/elif nach dem Fahrzeugtyp:

  for fahrzeug in (Auto(), Fahrrad()):
      fahrzeug.geraeusch()
         ├── Auto    ──> "Auto: Motor startet"
         └── Fahrrad ──> "Fahrrad: Klingel laeutet"

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Polymorphie  │ "Vielgestaltigkeit": Verschiedene Klassen teilen sich einen
               │ gemeinsamen Methodennamen, reagieren aber jeweils typgerecht.

  Override     │ Methodenüberschreibung: Eine Unterklasse ersetzt die geerbte
               │ Methode ihrer Basisklasse durch eine eigene Implementierung.

  Overload     │ Klassisches Methodenüberladen (mehrere gleichnamige Methoden
               │ mit anderer Parameterzahl) existiert in Python nicht – statt-
               │ dessen nutzen wir Default-Parameter oder *args.

Automatische Beispieltests (Doctests):
>>> [f.geraeusch() for f in (Auto(), Fahrrad())]
['Auto: Motor startet', 'Fahrrad: Klingel laeutet']
>>> addiere_flexibel(3, 4)
7
>>> addiere_flexibel(3, 4, 5)
12
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · GEMEINSAME SCHNITTSTELLE IN DER BASISKLASSE UND OVERRIDE IN UNTERKLASSEN
# ──────────────────────────────────────────────────────────────────────────────

class Fahrzeug:
    """Basisklasse mit gemeinsamer Schnittstelle ``geraeusch()``."""

    def geraeusch(self) -> str:
        return "Allgemeines Fahrzeuggeraeusch"


class Auto(Fahrzeug):
    """Überschreibt (Override) die Methode ``geraeusch()``."""

    def geraeusch(self) -> str:
        return "Auto: Motor startet"


class Fahrrad(Fahrzeug):
    """Überschreibt (Override) dieselbe Methode mit anderem Verhalten."""

    def geraeusch(self) -> str:
        return "Fahrrad: Klingel laeutet"


# ──────────────────────────────────────────────────────────────────────────────
#  2 · FLEXIBLE PARAMETERANZAHL STATT KLASSISCHEM OVERLOAD
# ──────────────────────────────────────────────────────────────────────────────
#  Dank c: int = 0 können wir addiere_flexibel() sowohl mit zwei als auch mit
#  drei Argumenten aufrufen.

def addiere_flexibel(a: int, b: int, c: int = 0) -> int:
    """Überladungs-ähnliches Verhalten in Python per Default-Parameter."""
    return a + b + c


# ──────────────────────────────────────────────────────────────────────────────
#  3 · POLYMORPHE SCHLEIFE LIVE IM TERMINAL TESTEN
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    for fahrzeug in (Auto(), Fahrrad()):
        print(fahrzeug.geraeusch())
    print("addiere_flexibel(3, 4):", addiere_flexibel(3, 4))
    print("addiere_flexibel(3, 4, 5):", addiere_flexibel(3, 4, 5))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Polymorphie und Methodenüberschreibung (Override):
#     Unterklassen überschreiben eine geerbte Methode unter derselben Signatur;
#     Aufrufer sprechen alle Objekte einheitlich an, ohne Typabfragen (if/elif).
#
#  2. Override vs. Overload in Python:
#     Override (Überschreibung in Unterklassen) ist nativ in Python enthalten;
#     klassisches statisches Overload wird in Python über Default-Parameter oder
#     *args / **kwargs abgebildet.
#
# ══════════════════════════════════════════════════════════════════════════════
