"""Kapitel 10 – Theorie 4: Globale Module, ``pip`` und PyPI-Sicherheit.

Globale Module sind Pakete von Drittanbietern (z. B. ``numpy``, ``pandas``,
``matplotlib``, ``requests``), die ueber den Paketmanager ``pip`` aus dem
Python Package Index (PyPI, https://pypi.org) installiert werden.

Wichtige Sicherheitsregeln bei PyPI:
1. Schreibweise genau pruefen (Schutz vor Typosquatting wie ``reqeusts``).
2. Projektseite, Pflegezustand und Downloadzahlen pruefen.
3. Pakete moeglichst in einer eigenen virtuellen Umgebung (``.venv``) installieren.

>>> pruefe_paket_vorhanden("math")
True
>>> pruefe_paket_vorhanden("dieses_paket_existiert_sicher_nicht_xyz123")
False
>>> baue_pip_befehl(["numpy", "pandas", "matplotlib"])
'python3 -m pip install numpy pandas matplotlib'
"""

import importlib.util


def pruefe_paket_vorhanden(paketname: str) -> bool:
    """Prueft ohne Absturz, ob ein Modul in der aktuellen Umgebung importierbar ist."""
    return importlib.util.find_spec(paketname) is not None


def baue_pip_befehl(pakete: list[str]) -> str:
    """Erzeugt den empfohlenen ``python3 -m pip install``-Befehl fuer eine Paketliste."""
    return "python3 -m pip install " + " ".join(pakete)


if __name__ == "__main__":
    zielpakete = ["numpy", "pandas", "matplotlib"]
    print("Installationsbefehl:", baue_pip_befehl(zielpakete))
    for name in zielpakete:
        status = "installiert" if pruefe_paket_vorhanden(name) else "nicht installiert"
        print(f"  - {name}: {status}")
