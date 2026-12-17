"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 14 · THEORIE 2
  Klare Namen, hilfreiche Kommentare und ordentlich sortierte Imports
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Die drei wichtigsten Namenskonventionen in Python sicher unterscheiden:
     snake_case, PascalCase (CamelCase) und GROSS_MIT_UNTERSTRICH.
  2. Blockkommentare und Inline-Kommentare sinnvoll einsetzen – das "Warum"
     erklären statt offensichtlichen Code noch einmal nachzuerzählen.
  3. Imports ganz oben in der Datei sauber in drei getrennte Gruppen ordnen.

Stell dir vor, wir öffnen nach sechs Monaten eine alte Datei und sehen sofort
am Namen, ob etwas eine Variable, eine Klasse oder eine feste Konstante ist.
Genau diese visuelle Orientierung sparen uns tausende unnötige Rückfragen.

Alle drei Ordnungsregeln aus PEP 8 auf einen Blick:

  1) Namenskonventionen:
  ┌─────────────────────────┬───────────────────────────────────────────────┐
  │ snake_case              │ Variablen, Funktionen, Methoden (kunden_name) │
  │ PascalCase / CamelCase  │ Klassen (KundenKonto, RechnungsPosten)        │
  │ GROSS_MIT_UNTERSTRICH   │ Konstanten (MAX_VERSUCHE, MWST_SATZ)          │
  └─────────────────────────┴───────────────────────────────────────────────┘

  2) Import-Reihenfolge (ganz oben in der Datei, 1 Leerzeile dazwischen):
  ┌─────────────────────────────────────────────────────────────────────────┐
  │ Block 1: Standardbibliothek   ->  import os, import sys                 │
  │                                   (1 Leerzeile)                         │
  │ Block 2: Drittanbieter        ->  import numpy, import requests         │
  │                                   (1 Leerzeile)                         │
  │ Block 3: Eigene Module        ->  from rechner import berechne_summe    │
  └─────────────────────────────────────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Bezeichner │ Der selbst gewählte Name einer Variable, Funktion, Methode,
             │ Klasse oder Konstante im Programmcode.

  snake_case │ Schreibweise komplett in Kleinbuchstaben mit Unterstrich
             │ zwischen Wörtern – Standard für Variablen und Funktionen.

  PascalCase │ Schreibweise, bei der jedes Wort mit einem Großbuchstaben
             │ beginnt (oft auch CamelCase genannt) – Standard für Klassen.

  Konstante  │ Ein fester Wert wie ein Steuersatz oder ein Limit, der sich
             │ im Lauf des Programms nicht ändert (GROSS_MIT_UNTERSTRICH).

  Block-     │ Ein mehrzeiliger Kommentar über einem Codeabschnitt: startet
  kommentar  │ mit "# ", nutzt ganze Sätze und teilt die Code-Einrückung.

  Inline-    │ Ein kurzer Kommentar am Ende derselben Codezeile mit genau
  kommentar  │ zwei Leerzeichen Abstand – sparsam und nur für das "Warum".

  Standard-  │ Alle fertigen Module, die direkt mit Python mitgeliefert
  bibliothek │ werden (z. B. os, sys, math, json) – kein Installieren nötig.

  Hilfs-     │ Eine kleine interne Funktion, deren Name mit "_" beginnt
  funktion   │ (z. B. "_normalisiere_import"), weil sie nur intern dient.

Automatische Beispieltests (Doctests):
>>> erkenne_namensstil("gesamt_preis")
'snake_case'
>>> erkenne_namensstil("KundenKonto")
'PascalCase'
>>> erkenne_namensstil("MAX_VERSUCHE")
'KONSTANTE'
>>> gruppiere_imports(["sys", "os"], ["requests"], ["mein_modul"])
'import os\\nimport sys\\n\\nimport requests\\n\\nimport mein_modul'
"""


# ────────────────────────────────────────────────────────────────────────────
#  1 · KONSTANTEN UND KOMMENTAR-DISZIPLIN AM LEBENDEN BEISPIEL
# ────────────────────────────────────────────────────────────────────────────
#  Wir starten oben in der Datei mit einer Konstanten. Weil sich dieses Limit
#  im Programmablauf nicht ändern soll, schreiben wir den Namen komplett groß
#  mit Unterstrich.
#
#  Dahinter siehst du einen echten Inline-Kommentar:
#  - Er steht mit genau 2 Leerzeichen Abstand hinter dem Code.
#  - Er plappert nicht "setzt MAX_VERSUCHE auf 3" nach, sondern erklärt kurz
#    das fachliche Warum hinter dem Wert.

MAX_VERSUCHE = 3  # Begrenzt fehlerhafte Anmeldeversuche gegen Missbrauch


# ────────────────────────────────────────────────────────────────────────────
#  2 · WIR PRÜFEN DEN NAMENSSTIL EINES PYTHON-BEZEICHNERS
# ────────────────────────────────────────────────────────────────────────────
#  Jetzt bauen wir gemeinsam eine Funktion, die einen Namen entgegennimmt und
#  sofort erkennt, welcher PEP-8-Schreibweise er entspricht. Dieser Block hier
#  ist übrigens ein klassischer Blockkommentar: "# " gefolgt von ganzen Sätzen.

def erkenne_namensstil(name: str) -> str:
    """Ordnet einen Python-Bezeichner seinem PEP-8-Namensstil zu."""

    # Ein leerer Text oder ein Name mit Leerzeichen ist in Python kein
    # gültiger Bezeichner – diesen Sonderfall fangen wir direkt zuerst ab.

    if not name or " " in name:
        return "ungueltig"

    # Fall 1 – Konstante:
    # Besteht der Name nur aus Großbuchstaben, Ziffern und Unterstrichen
    # (wie MAX_VERSUCHE oder MWST_SATZ), handelt es sich um eine Konstante.

    if name.isupper() and name.replace("_", "").isalnum():
        return "KONSTANTE"

    # Fall 2 – snake_case:
    # Besteht alles aus Kleinbuchstaben (optional mit Unterstrichen wie
    # gesamt_preis), passt das perfekt für Variablen, Funktionen und Methoden.

    if name.islower() and name.replace("_", "").isalnum():
        return "snake_case"

    # Fall 3 – PascalCase (CamelCase):
    # Beginnt der Name groß, enthält keinen Unterstrich und mischt Groß- und
    # Kleinbuchstaben (wie KundenKonto), ist es der Stil für Python-Klassen.

    if (
        name[0].isupper()
        and "_" not in name
        and name.isalnum()
        and any(zeichen.islower() for zeichen in name)
    ):
        return "PascalCase"

    # Alles andere (z. B. "mein_Kunde" oder "kundeName") mischt Stile.
    return "gemischt"


# ────────────────────────────────────────────────────────────────────────────
#  3 · WIR SORTIEREN IMPORTS IN DIE DREI PEP-8-BLÖCKE
# ────────────────────────────────────────────────────────────────────────────
#  Imports gehören immer ganz an den Dateianfang – niemals irgendwo mitten in
#  den Code verstreut. Zuerst schreiben wir eine kleine interne Hilfsfunktion
#  (erkennbar am führenden Unterstrich "_"), die einzelne Modulnamen in eine
#  fertige Import-Zeile umwandelt.

def _normalisiere_import(eintrag: str) -> str:
    """Ergänzt 'import ', falls nur ein reiner Modulname übergeben wurde."""
    text = eintrag.strip()
    if text.startswith(("import ", "from ")):
        return text
    return f"import {text}"


#  Nun fügen wir die drei Gruppen in der exakten PEP-8-Reihenfolge zusammen:
#  1. Standardbibliothek (kommt direkt mit Python)
#  2. Drittanbieter-Bibliotheken (z. B. per pip installiert)
#  3. Eigene, lokale Module aus unserem Projekt
#  Zwischen zwei vorhandenen Blöcken liegt immer genau eine Leerzeile ("\n\n").

def gruppiere_imports(
    standard: list[str],
    extern: list[str],
    lokal: list[str],
) -> str:
    """Formatiert Imports in 3 PEP-8-Blöcke mit je einer Leerzeile Abstand."""
    bloecke: list[str] = []

    for gruppe in (standard, extern, lokal):
        # Jede Gruppe sortieren wir alphabetisch, damit man fehlende Imports
        # sofort auf einen Blick entdeckt.
        zeilen = sorted(_normalisiere_import(eintrag) for eintrag in gruppe)
        if zeilen:
            bloecke.append("\n".join(zeilen))

    return "\n\n".join(bloecke)


# ────────────────────────────────────────────────────────────────────────────
#  4 · ZUM ABSCHLUSS PROBIEREN WIR ALLES LIVE IM TERMINAL AUS
# ────────────────────────────────────────────────────────────────────────────
#  Hier testen wir sowohl die Stil-Erkennung als auch die 3-Block-Ausgabe
#  für einen ordentlichen Dateikopf.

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


# ════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ════════════════════════════════════════════════════════════════════════════
#
#  1. Sprechende Namenskonventionen nach PEP 8:
#     Variablen, Funktionen und Methoden nutzen snake_case; Klassen nutzen
#     PascalCase (CamelCase); Konstanten nutzen GROSS_MIT_UNTERSTRICH.
#
#  2. Kommentare erklären das Warum, nicht das Was:
#     Blockkommentare stehen in ganzen Sätzen über einem Codeabschnitt;
#     Inline-Kommentare folgen mit mindestens 2 Leerzeichen Abstand hinter dem
#     Code und begründen fachliche Entscheidungen statt offensichtliche Syntax.
#
#  3. Drei-Block-Regel für Imports am Dateianfang:
#     Imports stehen gesammelt oben in der Datei – getrennt durch je eine
#     Leerzeile in der festen Reihenfolge: Standardbibliothek, Drittanbieter,
#     eigene Projektmodule.
#
# ════════════════════════════════════════════════════════════════════════════
