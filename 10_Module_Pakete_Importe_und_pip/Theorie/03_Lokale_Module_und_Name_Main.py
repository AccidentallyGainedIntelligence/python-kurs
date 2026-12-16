"""Kapitel 10 – Theorie 3: Lokale Module und der Schutz ``if __name__ == "__main__":``.

Typischer Fallstrick bei eigenen Modulen:
Wenn in einem eigenen Modul Code auf hoechster Ebene steht (z. B. ``print(...)``
oder ``input(...)``), wird dieser Code SOFORT beim ``import`` ausgefuehrt.
Mit ``if __name__ == "__main__":`` laeuft dieser Startcode nur dann, wenn die
Datei direkt gestartet wird — nicht aber, wenn ein anderes Skript sie importiert.

>>> begruesse("Ada")
'Hallo Ada, willkommen im eigenen Modul!'
>>> ist_direkt_gestartet("__main__")
True
>>> ist_direkt_gestartet("mathetools")
False
"""

MODUL_VERSION = "1.0"


def begruesse(name: str) -> str:
    """Beispiel-Funktion aus einem lokalen Modul (ohne Seiteneffekte beim Import)."""
    return f"Hallo {name}, willkommen im eigenen Modul!"


def ist_direkt_gestartet(modul_name: str) -> bool:
    """Zeigt die Pruefbedingung hinter ``if __name__ == '__main__':``.

    - Direkt gestartet: ``__name__`` hat den Wert ``"__main__"``.
    - Per ``import`` geladen: ``__name__`` traegt den Dateinamen des Moduls.
    """
    return modul_name == "__main__"


if __name__ == "__main__":
    print(f"Modul-Version: {MODUL_VERSION}")
    print(begruesse("Ada"))
    print("Direkt gestartet? ->", ist_direkt_gestartet(__name__))
