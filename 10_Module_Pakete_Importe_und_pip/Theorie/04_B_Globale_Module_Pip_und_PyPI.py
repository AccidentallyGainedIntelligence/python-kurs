"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 10 · THEORIE 4
  Drittanbieter-Pakete mit `pip`, PyPI-Sicherheit und `find_spec`
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie externe Pakete (`numpy`, `pandas`, `matplotlib`) über `pip`
     aus dem Python Package Index (PyPI) installiert werden.
  2. Die drei wichtigsten Sicherheitsregeln bei PyPI kennen (Typosquatting,
     Pflegezustand, virtuelle Umgebungen `.venv`).
  3. Mit `importlib.util.find_spec()` vorab prüfen, ob ein Paket installiert
     ist – ganz ohne Absturz.

Der Weg eines externen Pakets in unser Projekt:

  PyPI (pypi.org) ──python3 -m pip install──▶ .venv / site-packages ──▶ import numpy

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  pip        │ Der Standard-Paketmanager für Python, mit dem wir externe
             │ Bibliotheken installieren, aktualisieren oder entfernen.

  PyPI       │ "Python Package Index" (https://pypi.org) – das offizielle
             │ zentrale Verzeichnis für Python-Drittanbieter-Pakete.

  .venv      │ Virtuelle Umgebung: isoliert die installierten Pakete eines
             │ Projekts, damit sich verschiedene Projekte nicht stören.

  find_spec()│ Funktion aus `importlib.util`, die prüft, ob ein Modul vorhanden
             │ ist, ohne es bereits auszuführen (`None` = nicht gefunden).

Automatische Beispieltests (Doctests):
>>> pruefe_paket_vorhanden("math")
True
>>> pruefe_paket_vorhanden("dieses_paket_existiert_sicher_nicht_xyz123")
False
>>> baue_pip_befehl(["numpy", "pandas", "matplotlib"])
'python3 -m pip install numpy pandas matplotlib'
"""

import importlib.util


# ──────────────────────────────────────────────────────────────────────────────
#  1 · VERFÜGBARKEIT EINES PAKETS OHNE ABSTURZ PRÜFEN
# ──────────────────────────────────────────────────────────────────────────────
#  Mit `find_spec(paketname) is not None` erkennen wir sofort, ob ein Paket
#  importierbar ist – ohne einen `ModuleNotFoundError` auszulösen.

def pruefe_paket_vorhanden(paketname: str) -> bool:
    """Prueft ohne Absturz, ob ein Modul in der aktuellen Umgebung importierbar ist."""
    return importlib.util.find_spec(paketname) is not None


# ──────────────────────────────────────────────────────────────────────────────
#  2 · EMPFOHLENEN `pip`-BEFEHL ZUSAMMENBAUEN
# ──────────────────────────────────────────────────────────────────────────────
#  `python3 -m pip install ...` stellt sicher, dass `pip` exakt zur laufenden
#  Python-Installation gehört – so landen Pakete nie in der falschen Umgebung.

def baue_pip_befehl(pakete: list[str]) -> str:
    """Erzeugt den empfohlenen ``python3 -m pip install``-Befehl fuer eine Paketliste."""
    return "python3 -m pip install " + " ".join(pakete)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    zielpakete = ["numpy", "pandas", "matplotlib"]
    print("Installationsbefehl:", baue_pip_befehl(zielpakete))
    for name in zielpakete:
        status = "installiert" if pruefe_paket_vorhanden(name) else "nicht installiert"
        print(f"  - {name}: {status}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. `python3 -m pip install` statt bloßem `pip`:
#     Der Aufruf über `python3 -m pip` garantiert, dass das Paket genau in die
#     verwendete Python-Umgebung installiert wird.
#
#  2. Sicherheitsregeln bei Drittanbieter-Paketen:
#     Vor jeder Installation Paketnamen exakt gegen Tippfehler prüfen
#     (Typosquatting-Schutz), Pflegezustand kontrollieren und möglichst eine
#     virtuelle Umgebung (`.venv`) nutzen.
#
# ══════════════════════════════════════════════════════════════════════════════
