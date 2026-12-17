"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 14 · THEORIE 4
  Die Python-Dokumentation sicher nutzen und das Zen of Python verstehen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die fünf Bereiche der offiziellen Dokumentation (docs.python.org/3)
     kennen und wissen, wo man welche Antwort sofort findet.
  2. Ein praxisnahes Beispiel aus der Library Reference (json.dumps) sowie
     Pythons eingebaute Hilfe über help() und .__doc__ gezielt einsetzen.
  3. Die Leitgedanken aus dem Zen of Python (PEP 20) und bewährte Anlauf-
     stellen im Alltag (realpython.com, pypi.org, stackoverflow.com) nutzen.

Stell dir vor, niemand kennt alle tausenden Python-Funktionen auswendig –
auch erfahrene Entwickler schlagen täglich nach. Der entscheidende Vorteil
ist zu wissen, wo man schnell die verlässliche Original-Antwort findet.

Die 5 Bereiche auf https://docs.python.org/3 im Überblick:

  ┌─────────────────────┬───────────────────────────────────────────────────┐
  │ 1. Tutorial         │ Geführter Einstieg – ideal zum schrittweisen      │
  │                     │ Lernen neuer Grundkonzepte                        │
  ├─────────────────────┼───────────────────────────────────────────────────┤
  │ 2. Library Reference│ Alle eingebauten Module & Datentypen (json, math) │
  │                     │ – im Alltag mit Abstand am häufigsten genutzt     │
  ├─────────────────────┼───────────────────────────────────────────────────┤
  │ 3. Language Ref.    │ Exakte Grammatik und interne Sprachregeln         │
  ├─────────────────────┼───────────────────────────────────────────────────┤
  │ 4. PEPs             │ Design-Vorschläge wie PEP 8 (Stil) & PEP 20 (Zen) │
  ├─────────────────────┼───────────────────────────────────────────────────┤
  │ 5. How-to Guides    │ Kompakte Praxisleitfäden (z. B. Sortieren, Regex) │
  └─────────────────────┴───────────────────────────────────────────────────┘

  Drei berühmte Leitgedanken aus dem Zen of Python (PEP 20, "import this"):
  - "Simple is better than complex." (Einfach schlägt kompliziert)
  - "Readability counts." (Lesbarkeit zählt)
  - "There should be one-- and preferably only one --obvious way to do it."

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  docs.python│ Die offizielle Dokumentation unter https://docs.python.org/3 –
  .org/3     │ immer die erste, verlässlichste Quelle für Python 3.

  Library    │ Der Dokumentationsbereich für die Python-Standardbibliothek;
  Reference  │ erklärt jedes eingebaute Modul samt Übergabeparametern.

  json       │ Standardmodul für JSON ("JavaScript Object Notation"), das
             │ verbreitete Textformat für strukturierte Konfigurationsdaten.

  json.dumps │ Funktion aus dem json-Modul ("dump string"): wandelt ein
             │ Python-Wörterbuch in einen sauber formatierten JSON-Text um.

  help()     │ Eingebaute Python-Funktion, die im Terminal direkt die Doku
             │ eines Moduls, einer Klasse oder einer Funktion anzeigt.

  .__doc__   │ Das eingebaute Attribut, in dem Python den Docstring eines
             │ Objekts als normalen Text (str) für Abfragen bereithält.

  PEP 20     │ Das "Zen of Python" – 19 kurze Leitsätze von Tim Peters für
             │ klaren, idiomatischen Stil; erscheint bei "import this".

  PyPI       │ "Python Package Index" (pypi.org): offizielles Verzeichnis
             │ aller externen Python-Pakete, die per pip installiert werden.

Automatische Beispieltests (Doctests):
>>> formatiere_json_auszug({"b": 2, "a": 1})
'{\\n    "a": 1,\\n    "b": 2\\n}'
>>> erste_doku_zeile(formatiere_json_auszug)
'Formatiert ein Wörterbuch per json.dumps sortiert und eingerückt.'
>>> erste_doku_zeile(lambda: None)
'Keine Dokumentation vorhanden.'
"""


# ────────────────────────────────────────────────────────────────────────────
#  1 · WIR HOLEN UNS DAS STANDARDMODUL "json" AUS DER LIBRARY REFERENCE
# ────────────────────────────────────────────────────────────────────────────
#  Das Modul "json" gehört direkt zur Python-Standardbibliothek. Deshalb steht
#  der Import nach PEP 8 ganz oben im ersten Import-Block und benötigt keine
#  zusätzliche Installation über pip.

import json


# ────────────────────────────────────────────────────────────────────────────
#  2 · PRAXISBEISPIEL AUS DER LIBRARY REFERENCE: json.dumps()
# ────────────────────────────────────────────────────────────────────────────
#  Stell dir vor, wir schlagen in der Library Reference unter "json" nach, wie
#  wir ein Python-Wörterbuch gut lesbar als JSON-Text ausgeben. Dort finden
#  wir sofort zwei besonders hilfreiche Parameter für json.dumps():
#  - sort_keys=True: ordnet alle Schlüssel alphabetisch (reproduzierbar!)
#  - indent=4:       rückt jede Ebene um 4 Leerzeichen sauber ein.

def formatiere_json_auszug(daten: dict[str, int]) -> str:
    """Formatiert ein Wörterbuch per json.dumps sortiert und eingerückt."""
    return json.dumps(daten, sort_keys=True, indent=4)


# ────────────────────────────────────────────────────────────────────────────
#  3 · EINGEBAUTE HILFE DIREKT IN PYTHON: help() UND .__doc__
# ────────────────────────────────────────────────────────────────────────────
#  Oft brauchen wir den Browser gar nicht zu öffnen. Im Python-Terminal
#  liefert "help(json.dumps)" die komplette Anleitung direkt im Fenster.
#
#  Technisch liest help() dafür das Attribut ".__doc__" aus. Jetzt bauen wir
#  gemeinsam eine kleine Funktion, die genau dieses Attribut sicher ausliest
#  und uns die erste aussagekräftige Zusammenfassungszeile zurückgibt.

def erste_doku_zeile(objekt: object) -> str:
    """Liest die erste nicht-leere Zeile aus __doc__ eines Python-Objekts."""

    # Mit getattr(..., "__doc__", None) greifen wir sicher auf das Attribut
    # zu – selbst dann, wenn ein Objekt gar keinen Docstring besitzt.

    doku = getattr(objekt, "__doc__", None)
    if not isinstance(doku, str) or not doku.strip():
        return "Keine Dokumentation vorhanden."

    # Mehrzeilige Docstrings können mit einer leeren Zeile beginnen. Deshalb
    # gehen wir zeilenweise durch und liefern die erste echte Textzeile.

    for zeile in doku.splitlines():
        bereinigt = zeile.strip()
        if bereinigt:
            return bereinigt

    return "Keine Dokumentation vorhanden."


# ────────────────────────────────────────────────────────────────────────────
#  4 · ALLTAGSSUCHE, WEITERE QUELLEN UND LIVE-TEST IM TERMINAL
# ────────────────────────────────────────────────────────────────────────────
#  Ein bewährter Ablauf bei Fragen oder Fehlermeldungen im Alltag:
#  1. Zuerst kurz help(funktion) oder objekt.__doc__ direkt in Python prüfen.
#  2. Für genaue Parameter die Library Reference auf docs.python.org/3 lesen.
#  3. Bei Fehlermeldungen gezielt "python 3 <Fehlertyp> <Stichwort>" suchen.
#  4. Ergänzend helfen:
#     - realpython.com    (verständliche Praxis-Artikel mit Beispielen)
#     - pypi.org          (offizielle Paketseiten und Versionen)
#     - stackoverflow.com (konkrete Fehlerlösungen aus der Praxis)

if __name__ == "__main__":
    print("JSON-Ausgabe (Library Reference Beispiel):")
    print(formatiere_json_auszug({"umsatz": 420, "anzahl": 12}))
    print("Erste Doku-Zeile von json.dumps:")
    print(" ", erste_doku_zeile(json.dumps))
    print("Hinweis: 'import this' zeigt alle 19 Leitsätze von PEP 20.")


# ════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ════════════════════════════════════════════════════════════════════════════
#
#  1. Struktur der offiziellen Python-Dokumentation (docs.python.org/3):
#     Tutorial (Einstieg), Library Reference (Standardmodule wie json),
#     Language Reference (Sprachregeln), PEPs (Design-Entscheidungen) und
#     How-to Guides (thematische Praxisleitfäden).
#
#  2. Schnelle Selbsthilfe direkt im Interpreter:
#     Mit help(objekt) und dem Attribut objekt.__doc__ lassen sich Funktion,
#     Parameter und Beschreibung jedes dokumentierten Objekts sofort abrufen.
#
#  3. Zen of Python (PEP 20):
#     Leitsätze wie "Simple is better than complex", "Readability counts" und
#     "one obvious way to do it" bilden das Wertefundament für klaren Code.
#
#  4. Gezielte Recherche im Entwickleralltag:
#     Offizielle Dokumentation geht vor Sekundärquellen; realpython.com,
#     pypi.org und stackoverflow.com ergänzen sie bei Praxisfragen.
#
# ════════════════════════════════════════════════════════════════════════════
