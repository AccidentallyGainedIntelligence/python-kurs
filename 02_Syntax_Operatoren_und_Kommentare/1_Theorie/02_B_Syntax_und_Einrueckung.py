"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 02 · THEORIE 2
  Syntax und Einrückung: Wie Python Code-Blöcke erkennt
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie Python mithilfe von Doppelpunkt (:) und 4 Leerzeichen
     Einrückung zusammengehörige Code-Blöcke abgrenzt.
  2. Erleben, wann eine definierte Funktion tatsächlich ausgeführt wird —
     nämlich erst beim gezielten Aufruf mit ().
  3. Wissen, warum wir statt Semikolons (;) immer eigene Zeilen schreiben.

Stell dir vor, wir schreiben eine Arbeitsanweisung mit Unterpunkten. Andere
Programmiersprachen nutzen dafür geschweifte Klammern — Python nutzt direkt
die visuelle Einrückung von jeweils 4 Leerzeichen:

  def funktion():                    ◄── Doppelpunkt startet den Block
      print("Ebene 1")               ◄── 4 Leerzeichen  (Ebene 1)
      if True:
          print("Ebene 2")           ◄── 8 Leerzeichen  (Ebene 2)
  print("Außerhalb")                 ◄── 0 Leerzeichen  (Block beendet!)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Einrückung │ Der gezielte Abstand am Zeilenanfang (Standard: 4 Leerzeichen).
             │ Er ist in Python keine Dekoration, sondern verbindliche Syntax.

  Code-Block │ Mehrere zusammengehörige Anweisungen auf derselben Einrückungs-
             │ ebene, eingeleitet durch einen Doppelpunkt (:).

  def        │ Schlüsselwort für "define": Damit definieren wir eine eigene
             │ Funktion, die erst bei ihrem späteren Aufruf abläuft.

  if True:   │ Eine Bedingung (Kontrollstruktur), deren Block nur ausgeführt
             │ wird, wenn die Bedingung wahr (True) ist — hier also immer.

  Semikolon  │ Das Zeichen ";": Trennt technisch zwei Befehle in einer Zeile,
             │ erschwert aber die Lesbarkeit und wird in Python vermieden.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR BAUEN VERSCHACHTELTE EINRÜCKUNGSEBENEN
# ──────────────────────────────────────────────────────────────────────────────
#  Wir definieren eine kleine Funktion mit vier verschachtelten Ebenen.
#  Achte genau darauf, wie wir am Ende jeder if-Bedingung wieder 4 Leerzeichen
#  nach links zurückkehren — dadurch weiß Python exakt, zu welcher Ebene jede
#  print()-Zeile gehört.

def funktion():
    """Zeigt, wie Python anhand der 4 Leerzeichen erkennt, was zusammengehört."""
    print("Start der Funktion (Ebene 1)")
    if True:
        print("  Ebene 2 – innerhalb der 1. if-Bedingung")
        if True:
            print("    Ebene 3 – innerhalb der 2. if-Bedingung")
            if True:
                print("      Ebene 4 – innerhalb der 3. if-Bedingung")
            print("    Zurück auf Ebene 3")
        print("  Zurück auf Ebene 2")
    print("Zurück auf Ebene 1")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR VERLASSEN DEN BLOCK UND RUFEN DIE FUNKTION AUF
# ──────────────────────────────────────────────────────────────────────────────
#  Die nächste Zeile steht wieder ganz links am Rand (0 Leerzeichen Abstand).
#  Deshalb gehört sie nicht mehr zur Funktion und läuft sofort los — noch
#  bevor wir funktion() mit runden Klammern () tatsächlich aufrufen.

print("Vor dem Funktionsaufruf")

funktion()


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WARUM WIR AUF DAS SEMIKOLON (;) VERZICHTEN
# ──────────────────────────────────────────────────────────────────────────────
#  Technisch erlaubt Python ein Semikolon, um zwei Befehle in eine einzige
#  Zeile zu pressen. Im professionellen Code schreiben wir jedoch immer genau
#  eine Anweisung pro Zeile, damit wir Fehler schneller finden.

print("Hallo"); print("Welt")

print("Hallo")
print("Welt")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Strukturierung durch Einrückung (Indentation):
#     Code-Blöcke werden in Python durch einen Doppelpunkt (:) eingeleitet und
#     durch eine einheitliche Einrückung (Standard: 4 Leerzeichen nach PEP 8)
#     gebildet. Falsche Einrückungen erzeugen einen IndentationError.
#
#  2. Funktionsdefinition vs. Funktionsaufruf:
#     Eine mit def definierte Funktion wird beim Einlesen zunächst nur
#     gespeichert; ihr Code-Block läuft erst ab, wenn sie über funktion()
#     aufgerufen wird.
#
#  3. Eine Anweisung pro Zeile:
#     Mehrere Anweisungen per Semikolon (;) in einer Zeile sind zwar syntaktisch
#     zulässig, widersprechen aber den Stilregeln (PEP 8) für gute Lesbarkeit.
#
# ══════════════════════════════════════════════════════════════════════════════
