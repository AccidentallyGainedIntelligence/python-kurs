"""Kapitel 10 – Praxisaufgabe 2: Verzeichnis-Scanner mit dem ``os``-Modul.

>>> import os
>>> eintraege = scanne_verzeichnis(os.path.dirname(__file__))
>>> any(e["name"] == "02_A_Verzeichnis_Scanner.py" and e["dateityp"] == ".py" and e["groesse_bytes"] > 0 for e in eintraege)
True
"""

import os


# 1. Alle regulären Dateien eines Ordners mit Name, Größe und Endung erfassen
def scanne_verzeichnis(verzeichnis: str) -> list[dict[str, object]]:
    """Liest alle regulaeren Dateien in ``verzeichnis`` mit Name, Groesse und Endung."""
    if not os.path.isdir(verzeichnis):
        raise FileNotFoundError(f"Verzeichnis nicht gefunden: {verzeichnis}")

    ergebnis: list[dict[str, object]] = []
    for dateiname in sorted(os.listdir(verzeichnis)):
        vollpfad = os.path.join(verzeichnis, dateiname)
        if not os.path.isfile(vollpfad):
            continue

        _, endung = os.path.splitext(dateiname)
        ergebnis.append(
            {
                "name": dateiname,
                "groesse_bytes": os.path.getsize(vollpfad),
                "dateityp": endung if endung else "(keine Endung)",
            }
        )
    return ergebnis


# 2. Formatierte Übersicht im Terminal ausgeben
def gib_verzeichnis_uebersicht_aus(verzeichnis: str) -> None:
    """Gibt alle gefundenen Dateien uebersichtlich formatiert in der Konsole aus."""
    dateien = scanne_verzeichnis(verzeichnis)
    print(f"Verzeichnis: {verzeichnis} ({len(dateien)} Dateien)")
    for eintrag in dateien:
        print(
            f"  - {eintrag['name']} | "
            f"{eintrag['groesse_bytes']} Bytes | "
            f"Typ: {eintrag['dateityp']}"
        )


if __name__ == "__main__":
    gib_verzeichnis_uebersicht_aus(os.path.dirname(os.path.abspath(__file__)))
