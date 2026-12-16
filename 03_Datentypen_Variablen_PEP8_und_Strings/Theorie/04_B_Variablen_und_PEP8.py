"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · THEORIE 4
  Variablen, dynamische Typisierung und PEP-8-Namensregeln
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie Variablen in Python angelegt werden und ihren Datentyp
     zur Laufzeit wechseln können.
  2. Wissen, warum jede Variable vor einem In-Place-Operator (+=) zuerst
     initialisiert sein muss.
  3. Gültige von verbotenen Variablennamen unterscheiden und den PEP-8-Stil
     (snake_case) sicher anwenden.

Stell dir vor, wir vergeben Namen für Messwerte und Einstellungen in einem
größeren Projekt. Gute, regelkonforme Namen verhindern Syntaxfehler und machen
den Code für das ganze Team sofort verständlich:

  ┌────────────────────┬───────────────────────────────────────────────────┐
  │ Erlaubt (PEP 8)    │ Verboten (SyntaxError!)                           │
  ├────────────────────┼───────────────────────────────────────────────────┤
  │ meine_variable     │ 1a        (darf nicht mit einer Zahl beginnen)    │
  │ a1                 │ if        (reserviertes Python-Schlüsselwort)     │
  │ benutzer_name      │ a-b       (Bindestrich wird als Minus gelesen)    │
  │ gesamt_preis       │ a b       (Leerzeichen sind nicht erlaubt)        │
  └────────────────────┴───────────────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Initiali-  │ Das allererste Zuweisen eines Startwerts an eine neue Variable
  sierung    │ (z. B. z = 1). Ohne diesen Schritt existiert der Name nicht.

  NameError  │ Fehlermeldung von Python, wenn wir eine Variable lesen oder mit
             │ += verändern wollen, bevor sie jemals angelegt wurde.

  snake_case │ Der offizielle PEP-8-Namensstil für Variablen und Funktionen:
             │ alles kleingeschrieben, mehrere Wörter mit Unterstrich (_) getrennt.

  Mehrfach-  │ Zuweisung mehrerer Werte in einer Zeile (a, b = 1, 2) — auch
  zuweisung  │ ideal für den direkten Tausch zweier Werte ohne Hilfsvariable.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR INITIALISIEREN EINE VARIABLE UND WECHSELN IHREN TYP
# ──────────────────────────────────────────────────────────────────────────────
#  Die Variable "name" beginnt als Zeichenkette (str) und nimmt zwei Zeilen
#  später problemlos eine Ganzzahl (int) auf.

name = "wert"
print(name, type(name))

name = 12
print(name, type(name))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · VOR += MUSS DIE VARIABLE IMMER ZUERST EXISTIEREN
# ──────────────────────────────────────────────────────────────────────────────
#  Würden wir direkt "z += 1" schreiben, ohne z vorher anzulegen, bricht
#  Python sofort mit einem NameError ab. Deshalb initialisieren wir z zuerst
#  mit 1 und erhöhen es erst danach.

z = 1
z += 1
print("z nach Initialisierung und += 1:", z)


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR VERGEBEN SAUBERE NAMEN NACH PEP 8
# ──────────────────────────────────────────────────────────────────────────────
#  Buchstaben, Unterstriche und Ziffern (ab dem zweiten Zeichen) sind erlaubt.
#  Verboten sind dagegen führende Ziffern (1a), Schlüsselwörter (if),
#  Bindestriche (a-b) und Leerzeichen (a b).

meine_variable = 10
a1 = 1


# ──────────────────────────────────────────────────────────────────────────────
#  4 · WIR NUTZEN MEHRFACHZUWEISUNG UND DIREKTEN TAUSCH
# ──────────────────────────────────────────────────────────────────────────────
#  Mit Kommas legen wir vier Variablen in einer Zeile an und vertauschen
#  anschließend a und b elegant über Kreuz.

a, b, c, d = 1, 2, 3, 4
print("Mehrere Variablen:", a, b, c, d)

a, b = b, a
print("Nach dem Tausch (a, b):", a, b)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Gültige Bezeichner (Identifier):
#     Variablennamen dürfen nur Buchstaben, Ziffern und Unterstriche enthalten,
#     nicht mit einer Ziffer beginnen und kein reserviertes Schlüsselwort sein.
#     Nach PEP 8 gilt snake_case (z. B. meine_variable).
#
#  2. Initialisierungspflicht vor Lesezugriff:
#     Ein kombinierter Operator wie z += 1 liest zuerst den aktuellen Wert von
#     z; existiert z noch nicht, entsteht ein NameError.
#
#  3. Dynamische Typisierung und Mehrfachzuweisung:
#     Variablen können zur Laufzeit Objekte wechselnder Datentypen referenzieren.
#     Über a, b = b, a lassen sich Werte atomar ohne Hilfsvariable tauschen.
#
# ══════════════════════════════════════════════════════════════════════════════
