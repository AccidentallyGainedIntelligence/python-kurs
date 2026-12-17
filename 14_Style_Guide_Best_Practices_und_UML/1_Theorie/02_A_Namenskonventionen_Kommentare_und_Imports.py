"""Kapitel 14 · Theorie 2 (A) – Namenskonventionen, Kommentare und Imports.

Regeln im Überblick:
- snake_case für Variablen, Funktionen und Methoden.
- PascalCase (CamelCase) für Klassen.
- GROSS_MIT_UNTERSTRICH für Konstanten.
- Blockkommentare erklären Abschnitte, Inline-Kommentare stehen mit
  2 Leerzeichen Abstand hinter Code und erklären das Warum statt das Was.
- Imports stehen ganz oben in 3 Blöcken mit je einer Leerzeile dazwischen:
  1. Standardbibliothek, 2. Drittanbieter, 3. Eigene Module.

>>> erkenne_namensstil("gesamt_preis")
'snake_case'
>>> erkenne_namensstil("KundenKonto")
'PascalCase'
>>> erkenne_namensstil("MAX_VERSUCHE")
'KONSTANTE'
>>> gruppiere_imports(["sys", "os"], ["requests"], ["mein_modul"])
'import os\\nimport sys\\n\\nimport requests\\n\\nimport mein_modul'
"""

MAX_VERSUCHE = 3  # Konstante: wird zur Laufzeit nicht verändert


def erkenne_namensstil(name: str) -> str:
    """Ordnet einen Python-Bezeichner seinem PEP-8-Namensstil zu."""
    if not name or " " in name:
        return "ungueltig"
    # Konstanten bestehen aus Großbuchstaben und Unterstrichen
    if name.isupper() and name.replace("_", "").isalnum():
        return "KONSTANTE"
    # Variablen, Funktionen und Methoden nutzen Kleinbuchstaben mit "_"
    if name.islower() and name.replace("_", "").isalnum():
        return "snake_case"
    # Klassen beginnen groß und verzichten auf Unterstriche
    if (
        name[0].isupper()
        and "_" not in name
        and name.isalnum()
        and any(zeichen.islower() for zeichen in name)
    ):
        return "PascalCase"
    return "gemischt"


def _normalisiere_import(eintrag: str) -> str:
    """Ergänzt 'import ', falls nur ein reiner Modulname übergeben wurde."""
    text = eintrag.strip()
    if text.startswith(("import ", "from ")):
        return text
    return f"import {text}"


def gruppiere_imports(
    standard: list[str],
    extern: list[str],
    lokal: list[str],
) -> str:
    """Formatiert Imports in 3 PEP-8-Blöcke mit je einer Leerzeile Abstand."""
    bloecke: list[str] = []
    for gruppe in (standard, extern, lokal):
        zeilen = sorted(_normalisiere_import(eintrag) for eintrag in gruppe)
        if zeilen:
            bloecke.append("\n".join(zeilen))
    return "\n\n".join(bloecke)


if __name__ == "__main__":
    for bezeichner in ("gesamt_preis", "KundenKonto", "MAX_VERSUCHE"):
        print(f"{bezeichner:15} -> {erkenne_namensstil(bezeichner)}")

    print("\nPEP-8-Import-Struktur:")
    print(
        gruppiere_imports(
            standard=["sys", "os"],
            extern=["numpy", "requests"],
            lokal=["from rechner import berechne_summe"],
        )
    )
