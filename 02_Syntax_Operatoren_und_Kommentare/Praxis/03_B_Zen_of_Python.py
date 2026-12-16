r'''
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 02 · PRAXIS 3
  Das „Zen of Python“ (import this) und mehrzeilige Zeichenketten
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit dem Schlüsselwort import ein fertiges Python-Modul einbinden.
  2. Die wichtigsten Design-Prinzipien von Python ("Zen of Python") kennenlernen.
  3. Mehrzeilige Zeichenketten in dreifachen Anführungszeichen (""" ... """)
     sicher für längere Ausgabetexte nutzen.

Stell dir vor, wir arbeiten in einem Entwicklungsteam und möchten einen
gemeinsamen Maßstab für guten, wartbaren Code. Python bringt seine eigene
Philosophie direkt eingebaut mit — ein einziges "import this" genügt:

  import this   ──►   lädt das eingebaute Modul "this"
                      und druckt sofort 19 Leitsätze ins Terminal

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  import     │ Schlüsselwort, mit dem wir fertige Module (Sammlungen von
             │ Funktionen und Code) aus der Standardbibliothek laden.

  Modul      │ Eine eigene Python-Datei mit wiederverwendbarem Code — etwa
             │ datetime für Daten, json für Web-Schnittstellen oder hier this.

  \n         │ Escape-Sequenz für einen Zeilenumbruch (Newline) innerhalb einer
             │ Zeichenkette — erzeugt hier eine saubere Leerzeile als Abstand.

  """..."""  │ Dreifache Anführungszeichen für mehrzeilige Zeichenketten: Alle
             │ Zeilenumbrüche dazwischen werden exakt so ausgegeben.
'''

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR LADEN DAS EINGEBAUTE MODUL "this"
# ──────────────────────────────────────────────────────────────────────────────
#  Sobald Python die Zeile "import this" ausführt, erscheint das englische
#  Original des "Zen of Python" automatisch im Terminal.

import this


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR GEBEN DIE DEUTSCHE ÜBERTRAGUNG ALS MEHRZEILIGEN TEXT AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst setzen wir mit \n eine kleine Leerzeile als Trennung. Danach geben
#  wir alle Leitsätze in einem einzigen print()-Aufruf über eine mehrzeilige
#  Zeichenkette aus — genauso wie man es in Projekten für Hilfetexte oder
#  E-Mail-Vorlagen macht.

print("\n--- Deutsche Übersetzung (sinngemäß) ---")

print("""
Schön ist besser als hässlich.
Explizit ist besser als implizit.
Einfach ist besser als komplex.
Komplex ist besser als verschachtelt.
Flach ist besser als tief.
Lesbarkeit zählt.
Spezialfälle sind nicht besonders genug, um die Regeln zu brechen.
Obwohl Praxistauglichkeit Reinheit schlägt.
Fehler sollten niemals stillschweigend übergangen werden –
es sei denn, sie werden ausdrücklich abgefangen.
Bei Unklarheit: widerstehe der Versuchung zu raten.
Es sollte einen – und möglichst nur einen – offensichtlichen Weg geben.
Jetzt ist besser als nie (obwohl nie oft besser ist als sofort).
Wenn die Lösung schwer zu erklären ist, ist sie eine schlechte Idee.
Wenn sie leicht zu erklären ist, könnte sie eine gute Idee sein.
Namensräume sind eine großartige Idee – lasst uns mehr davon nutzen!
""")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Module importieren:
#     Mit import <modulname> bindet Python ein externes oder in der
#     Standardbibliothek enthaltenes Modul ein; beim ersten Import wird der
#     Top-Level-Code des Moduls einmalig ausgeführt.
#
#  2. Mehrzeilige Zeichenketten:
#     Zeichenketten in dreifachen Anführungszeichen (""" ... """) erstrecken
#     sich über mehrere Zeilen und übernehmen sämtliche Zeilenumbrüche direkt.
#
#  3. Lesbarkeit als Leitprinzip (PEP 20 / Zen of Python):
#     Einfacher, flacher und expliziter Code ist komplexen, tief verschachtelten
#     Konstruktionen stets vorzuziehen.
#
# ══════════════════════════════════════════════════════════════════════════════
