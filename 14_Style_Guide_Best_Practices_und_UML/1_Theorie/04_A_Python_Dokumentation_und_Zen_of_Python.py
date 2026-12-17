"""Kapitel 14 · Theorie 4 (A) – Python-Doku und Zen of Python (PEP 20).

Orientierung in der offiziellen Dokumentation (https://docs.python.org/3):
1. Tutorial           – geführter Einstieg in die Sprache.
2. Library Reference  – Nachschlagewerk für Standardmodule (z. B. json).
3. Language Reference – exakte Sprachregeln und Syntax.
4. PEPs               – Design-Vorschläge wie PEP 8 und PEP 20.
5. How-to Guides      – praxisnahe Anleitungen für konkrete Aufgaben.

Eingebaute Hilfe: help(objekt) und objekt.__doc__.
Zen of Python (PEP 20, abrufbar per 'import this'):
- Simple is better than complex.
- Readability counts.
- There should be one-- and preferably only one --obvious way to do it.
Weitere Quellen: realpython.com, pypi.org, stackoverflow.com.

>>> formatiere_json_auszug({"b": 2, "a": 1})
'{\\n    "a": 1,\\n    "b": 2\\n}'
>>> erste_doku_zeile(formatiere_json_auszug)
'Formatiert ein Wörterbuch per json.dumps sortiert und eingerückt.'
>>> erste_doku_zeile(lambda: None)
'Keine Dokumentation vorhanden.'
"""

import json


def formatiere_json_auszug(daten: dict[str, int]) -> str:
    """Formatiert ein Wörterbuch per json.dumps sortiert und eingerückt."""
    return json.dumps(daten, sort_keys=True, indent=4)


def erste_doku_zeile(objekt: object) -> str:
    """Liest die erste nicht-leere Zeile aus __doc__ eines Python-Objekts."""
    doku = getattr(objekt, "__doc__", None)
    if not isinstance(doku, str) or not doku.strip():
        return "Keine Dokumentation vorhanden."
    for zeile in doku.splitlines():
        bereinigt = zeile.strip()
        if bereinigt:
            return bereinigt
    return "Keine Dokumentation vorhanden."


if __name__ == "__main__":
    print("JSON-Ausgabe (Library Reference Beispiel):")
    print(formatiere_json_auszug({"umsatz": 420, "anzahl": 12}))
    print("Erste Doku-Zeile von json.dumps:")
    print(" ", erste_doku_zeile(json.dumps))
    print("Hinweis: 'import this' zeigt alle 19 Leitsätze von PEP 20.")
