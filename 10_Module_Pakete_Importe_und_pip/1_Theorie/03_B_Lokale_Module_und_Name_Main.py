"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 10 · THEORIE 3
  Lokale Module sauber aufbauen mit `if __name__ == "__main__":`
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, was beim `import` einer eigenen `.py`-Datei im Hintergrund
     passiert (alle Top-Level-Anweisungen laufen sofort los!).
  2. Mit `if __name__ == "__main__":` Start- und Testcode zuverlässig vor
     ungewollter Ausführung beim Importieren schützen.

So setzt Python die magische Variable `__name__` je nach Startart:

  Direkt gestartet (`python3 mein_modul.py`) ──▶ __name__ == "__main__"  (Block läuft!)
  Per Import geladen (`import mein_modul`)   ──▶ __name__ == "mein_modul" (Block übersprungen!)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  __name__   │ Eine von Python automatisch gesetzte Modulvariable: `"__main__"`
             │ beim direkten Start, sonst der Modulname ohne `.py`.

  Entry-     │ Der Einstiegsblock `if __name__ == "__main__":`, in dem wir
  Point      │ Demo-Ausgaben, Tests oder den Programmstart kapseln.

  lokales    │ Eine selbst geschriebene `.py`-Datei im selben Projektordner,
  Modul      │ die von anderen Dateien importiert werden kann.

Automatische Beispieltests (Doctests):
>>> begruesse("Ada")
'Hallo Ada, willkommen im eigenen Modul!'
>>> ist_direkt_gestartet("__main__")
True
>>> ist_direkt_gestartet("mathetools")
False
"""

MODUL_VERSION = "1.0"


# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIEDERVERWENDBARE FUNKTIONEN OHNE IMPORT-SEITENEFFEKTE
# ──────────────────────────────────────────────────────────────────────────────
#  Konstanten und Funktionsdefinitionen dürfen auf oberster Ebene stehen –
#  `print()` oder `input()` dagegen gehören immer in Funktionen oder den
#  `__main__`-Block.

def begruesse(name: str) -> str:
    """Beispiel-Funktion aus einem lokalen Modul (ohne Seiteneffekte beim Import)."""
    return f"Hallo {name}, willkommen im eigenen Modul!"


def ist_direkt_gestartet(modul_name: str) -> bool:
    """Zeigt die Pruefbedingung hinter ``if __name__ == '__main__':``.

    - Direkt gestartet: ``__name__`` hat den Wert ``"__main__"``.
    - Per ``import`` geladen: ``__name__`` traegt den Dateinamen des Moduls.
    """
    return modul_name == "__main__"


# ──────────────────────────────────────────────────────────────────────────────
#  2 · DER SCHUTZBLOCK `if __name__ == "__main__":`
# ──────────────────────────────────────────────────────────────────────────────
#  Wenn eine andere Datei dieses Modul importiert, wird dieser untere Teil
#  komplett übersprungen – `begruesse()` steht aber sofort sauber bereit.

if __name__ == "__main__":
    print(f"Modul-Version: {MODUL_VERSION}")
    print(begruesse("Ada"))
    print("Direkt gestartet? ->", ist_direkt_gestartet(__name__))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Import führt Top-Level-Code aus:
#     Beim ersten `import` liest und startet Python die gesamte Datei von oben
#     nach unten. Ungeschützte `print()`- oder `input()`-Aufrufe laufen sofort mit.
#
#  2. Doppelte Nutzbarkeit durch `__name__ == "__main__"`:
#     Mit dem Schutzblock lässt sich dieselbe Datei sowohl eigenständig starten
#     als auch sauber und ohne Seiteneffekte in andere Programme importieren.
#
# ══════════════════════════════════════════════════════════════════════════════
