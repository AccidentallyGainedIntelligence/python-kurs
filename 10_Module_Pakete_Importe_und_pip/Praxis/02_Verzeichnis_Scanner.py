"""Kapitel 10 – Praxisaufgabe 2: Verzeichnis-Scanner mit dem ``os``-Modul.

Aufgabenstellung:
Implementiere eine Funktion, die sämtliche Dateien in einem angegebenen
Ordnerpfad erfasst und jeweils Dateiname, Größe in Bytes sowie die Dateiendung
übersichtlich auflistet.

>>> import os
>>> eintraege = scanne_verzeichnis(os.path.dirname(__file__))
>>> any(e["name"] == "02_Verzeichnis_Scanner.py" and e["dateityp"] == ".py" and e["groesse_bytes"] > 0 for e in eintraege)
True
"""

import os


def scanne_verzeichnis(verzeichnis: str) -> list[dict[str, object]]:
    """Liest alle regulaeren Dateien in ``verzeichnis`` mit Name, Groesse und Endung.

    Unterordner werden uebersprungen (``os.path.isfile``), damit nur echte
    Dateien mit ihrer Byte-Groesse und Dateiendung erfasst werden.
    """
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
