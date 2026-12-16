"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 10 · PRAXISAUFGABE 3
  `pip`-Pakete programmatisch prüfen und Versionsnummern auslesen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit `importlib.import_module(paket)` Pakete anhand ihres Namens als String
     dynamisch laden.
  2. Mit `getattr(modul, "__version__", ...)` sicher die installierte
     Versionsnummer auslesen.
  3. Fehlende Pakete mit `try ... except ModuleNotFoundError` freundlich
     abfangen statt das Skript abstürzen zu lassen.

Aufgabenstellung:
Installiere die Drittanbieter-Pakete `numpy`, `pandas` und `matplotlib`
über `pip` in deiner Python-Umgebung und prüfe anschließend programmatisch,
ob sich alle drei importieren lassen und welche Versionsnummern installiert sind.

So prüft unsere Schleife jedes gewünschte Paket sicher ab:

  paket = "numpy" ──▶ importlib.import_module("numpy")
                         ├── Erfolg ──▶ getattr(modul, "__version__")
                         └── ModuleNotFoundError ──▶ klarer `pip install`-Hinweis

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  import_    │ Funktion aus `importlib`, um ein Modul dynamisch über einen
  module()   │ Textnamen (String) zu importieren – ideal für Schleifen.

  getattr()  │ Liest ein Attribut (hier `__version__`) von einem Objekt aus und
             │ liefert einen Ersatzwert, falls das Attribut fehlt.

  try/except │ Fehlerbehandlung: Fängt einen `ModuleNotFoundError` gezielt ab,
             │ damit ein fehlendes Paket keinen Programmabbruch verursacht.

Automatische Beispieltests (Doctests):
>>> ergebnis = pruefe_datenpakete()
>>> set(ergebnis.keys()) == {"numpy", "matplotlib", "pandas"}
True
"""

import importlib

ZIEL_PAKETE = ("numpy", "matplotlib", "pandas")


# ──────────────────────────────────────────────────────────────────────────────
#  1 · PAKETE IMPORTIEREN UND VERSIONEN SICHER AUSLESEN
# ──────────────────────────────────────────────────────────────────────────────
#  Jedes Paket aus `ZIEL_PAKETE` wird einzeln geprüft. Fehlt eines davon, trägt
#  die Funktion direkt den passenden `python3 -m pip install`-Befehl ein.

def pruefe_datenpakete() -> dict[str, str]:
    """Prueft die drei Pakete und liefert die installierte Version oder einen Hinweis.

    Falls ein Paket in der aktuellen Python-Umgebung noch fehlt, bricht das
    Programm nicht mit einem unlesbaren Fehler ab, sondern meldet klar den
    passenden ``pip install``-Hinweis.
    """
    versionen: dict[str, str] = {}
    for paket in ZIEL_PAKETE:
        try:
            modul = importlib.import_module(paket)
            versionen[paket] = getattr(modul, "__version__", "installiert (ohne __version__)")
        except ModuleNotFoundError:
            versionen[paket] = "NICHT INSTALLIERT (Installation: python3 -m pip install " + paket + ")"
    return versionen


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=== Versionstest fuer numpy, matplotlib und pandas ===")
    for name, status in pruefe_datenpakete().items():
        print(f"  {name}: {status}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Dynamische Importe mit `importlib.import_module`:
#     Wenn Modulnamen erst zur Laufzeit als Strings vorliegen (z. B. in einem
#     Tuple oder einer Konfigurationsdatei), ist `import_module()` das Mittel
#     der Wahl.
#
#  2. Robuste Fehlerbehandlung bei fehlenden Paketen:
#     `except ModuleNotFoundError` fängt ausschließlich fehlende Module ab und
#     liefert Nutzenden eine sofort umsetzbare Installationsanweisung.
#
# ══════════════════════════════════════════════════════════════════════════════
