r'''
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 02 · THEORIE 4
  Kommentare (#) und Docstrings: Code verständlich dokumentieren
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Den Unterschied zwischen normalen #-Kommentaren und echten Docstrings
     klipp und klar verstehen.
  2. Code-Zeilen beim Fehlersuchen sauber auskommentieren können.
  3. Einen Funktions-Docstring direkt über das Attribut __doc__ auslesen.

Stell dir vor, wir öffnen in drei Monaten ein eigenes Python-Skript erneut
oder arbeiten im Team an derselben Datei. Gute Kommentare und Docstrings
sorgen dafür, dass wir sofort wieder verstehen, was jede Stelle tut:

  ┌──────────────────┬─────────────────────────────────────────────────────┐
  │ # Kommentar      │ Wird von Python beim Ausführen komplett ignoriert.  │
  │                  │ Gedacht für kurze Hinweise im Code.                 │
  ├──────────────────┼─────────────────────────────────────────────────────┤
  │ """Docstring"""  │ Steht ganz oben in einer Datei oder unter def ...:  │
  │                  │ Python speichert ihn als echte Dokumentation ab!    │
  └──────────────────┴─────────────────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Kommentar  │ Ein Hinweis ab dem Zeichen #, den Python vollständig überliest.
             │ Inline-Kommentare hinter Code stehen mit 2 Leerzeichen Abstand.

  PEP 8      │ Der offizielle Stil-Leitfaden für sauberen, einheitlichen
             │ Python-Code (regelt z. B. Einrückung und Kommentar-Abstände).

  Docstring  │ Kurz für "Documentation String": Eine Zeichenkette in dreifachen
             │ Anführungszeichen direkt am Kopf einer Datei, Klasse oder Funktion.

  __doc__    │ Ein eingebautes Attribut jeder Python-Funktion, über das wir
             │ ihren gespeicherten Docstring jederzeit im Code abfragen können.
'''

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR NUTZEN NORMALE KOMMENTARE UND INLINE-KOMMENTARE
# ──────────────────────────────────────────────────────────────────────────────
#  Ein Kommentar in einer eigenen Zeile beginnt mit # und einem Leerzeichen.
#  Steht der Kommentar direkt hinter einer Code-Zeile (Inline-Kommentar),
#  halten wir nach PEP 8 immer genau zwei Leerzeichen Abstand zum Code.

print("Hallo")  # Inline-Kommentar: immer 2 Leerzeichen Abstand zum Code (PEP 8)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR DEAKTIVIEREN EINE ZEILE DURCH AUSKOMMENTIEREN
# ──────────────────────────────────────────────────────────────────────────────
#  Beim Testen oder Fehlersuchen müssen wir Code nicht sofort löschen. Setzen
#  wir einfach ein # an den Zeilenanfang, überspringt Python diese Anweisung:

# print("Diese Zeile wird übersprungen!")


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR SCHREIBEN EINEN DOCSTRING UND LESEN IHN ÜBER __doc__ AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Direkt in der ersten Zeile unterhalb von def begruessung(): steht unser
#  Docstring. Python speichert diesen Text dauerhaft an der Funktion — so
#  zeigen ihn Entwicklungsumgebungen beim Überfahren mit der Maus automatisch
#  an, und wir können ihn sogar mit begruessung.__doc__ ausgeben.

def begruessung():
    """Gibt eine freundliche Begrüßung im Terminal aus."""
    print("Willkommen zu Python!")


begruessung()
print("Gespeicherter Docstring der Funktion:", begruessung.__doc__)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Kommentar (#) vs. Docstring:
#     Zeilen- und Inline-Kommentare (#) werden vom Interpreter verworfen.
#     Docstrings (erste Zeichenkette in Modul, Klasse oder Funktion) bleiben
#     zur Laufzeit im Attribut __doc__ erhalten und werden von help() genutzt.
#
#  2. Auskommentieren beim Debugging:
#     Durch Voranstellen von # lassen sich einzelne Anweisungen temporär von
#     der Ausführung ausschließen, ohne den Quelltext zu entfernen.
#
#  3. Stilregel nach PEP 8:
#     Kommentare beginnen mit # gefolgt von einem Leerzeichen; Inline-Kommentare
#     werden durch mindestens zwei Leerzeichen vom vorhergehenden Code getrennt.
#
# ══════════════════════════════════════════════════════════════════════════════
