"""Kapitel 10 – Praxisaufgabe 3: ``pip``-Installation und Versionstest.

Aufgabenstellung:
Installiere die Drittanbieter-Pakete ``numpy``, ``pandas`` und ``matplotlib``
über ``pip`` in deiner Python-Umgebung und prüfe anschließend programmatisch,
ob sich alle drei importieren lassen und welche Versionsnummern installiert sind.

>>> ergebnis = pruefe_datenpakete()
>>> set(ergebnis.keys()) == {"numpy", "matplotlib", "pandas"}
True
"""

import importlib


ZIEL_PAKETE = ("numpy", "matplotlib", "pandas")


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


if __name__ == "__main__":
    print("=== Versionstest fuer numpy, matplotlib und pandas ===")
    for name, status in pruefe_datenpakete().items():
        print(f"  {name}: {status}")
