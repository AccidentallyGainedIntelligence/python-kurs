"""Kapitel 10 – Theorie 3: Lokale Module und der Schutz ``if __name__ == "__main__":``.

>>> begruesse("Ada")
'Hallo Ada, willkommen im eigenen Modul!'
>>> ist_direkt_gestartet("__main__")
True
>>> ist_direkt_gestartet("mathetools")
False
"""

MODUL_VERSION = "1.0"


# 1. Saubere Modul-Funktion ohne Seiteneffekte beim Import
def begruesse(name: str) -> str:
    """Beispiel-Funktion aus einem lokalen Modul (ohne Seiteneffekte beim Import)."""
    return f"Hallo {name}, willkommen im eigenen Modul!"


# 2. Prüfbedingung für Direktstart vs. Import
def ist_direkt_gestartet(modul_name: str) -> bool:
    """Zeigt die Pruefbedingung hinter ``if __name__ == '__main__':``."""
    return modul_name == "__main__"


# 3. Startcode läuft nur bei direkter Ausführung, nicht beim Import
if __name__ == "__main__":
    print(f"Modul-Version: {MODUL_VERSION}")
    print(begruesse("Ada"))
    print("Direkt gestartet? ->", ist_direkt_gestartet(__name__))
