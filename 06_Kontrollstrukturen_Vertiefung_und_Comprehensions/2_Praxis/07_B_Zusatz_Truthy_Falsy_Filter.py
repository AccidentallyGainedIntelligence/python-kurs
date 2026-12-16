"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · VERTIEFUNG 7
  Truthy-Werte zählen und Falsy-Einträge per List Comprehension bereinigen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine gemischte Datenliste durchlaufen, alle truthy-Werte samt ihrem
     Datentyp anzeigen und ihre Gesamtzahl ermitteln.
  2. Mit einer einzigen List Comprehension alle leeren und nullwertigen
     (falsy) Einträge sauber aussortieren.

Stell dir vor, wir bekommen Rohdaten aus einem Web-Formular oder einer
Schnittstelle (API): Dazwischen stecken leere Strings (""), fehlende Felder
(None), leere Listen ([]) und Nullen. Mit dem Truthy-/Falsy-Filter säubern
wir die gesamte Liste in einer einzigen Zeile.

Vorher und nachher im Überblick:

  Vorher:   [0, "", None, "Python", 2.71, [], {}, [10, 20], False, True, set()]
                           ──────   ────           ───────          ────
  Nachher:                ["Python", 2.71,         [10, 20],        True]

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  type(x)    │ Gibt die Klasse/den Datentyp eines Werts zurück; mit .__name__
  .__name__  │ erhalten wir den sauberen Kurznamen (z. B. "str" oder "float").

  repr()     │ Zeigt Werte eindeutig inkl. Anführungszeichen an ("'Python'").

  [x for x   │ List Comprehension mit Truthy-Filter: Übernimmt genau die
  in d if x] │ Elemente aus d, die im booleschen Kontext als True gelten.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR UNTERSUCHEN ALLE TRUTHY-ELEMENTE UND ZÄHLEN SIE MIT
# ──────────────────────────────────────────────────────────────────────────────
#  In der Schleife prüft "if element:" automatisch den Wahrheitswert jedes
#  Eintrags. Für jeden Treffer geben wir Wert und Datentyp aus und erhöhen
#  unseren Zähler anzahl_truthy um 1.

data = [0, "", None, "Python", 2.71, [], {}, [10, 20], False, True, set()]

anzahl_truthy = 0
print("Gefundene truthy-Elemente:")
for element in data:
    if element:
        print(f" - {repr(element)} (Typ: {type(element).__name__})")
        anzahl_truthy += 1

print("Anzahl aller truthy-Werte:", anzahl_truthy)


# ──────────────────────────────────────────────────────────────────────────────
#  2 · JETZT BEREINIGEN WIR DIE LISTE IN EINER ZEILE PER LIST COMPREHENSION
# ──────────────────────────────────────────────────────────────────────────────
#  Die Ursprungsliste "data" bleibt unverändert; bereinigte_daten enthält nur
#  noch die vier gefüllten, wahren Einträge.

bereinigte_daten = [element for element in data if element]
print("Bereinigte Liste (nur truthy):", bereinigte_daten)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Datenbereinigung mit List Comprehension:
#     [e for e in daten if e] filtert in einem Ausdruck alle Falsy-Werte
#     (None, 0, "", [], {}, set(), False) heraus.
#
#  2. Vorsicht bei legitimen Nullwerten:
#     Wenn die Zahl 0 oder False fachlich gültige Messwerte sind, darf nicht
#     pauschal per "if e" gefiltert werden, sondern gezielt z. B. "if e is not None".
#
#  3. Typinspektion zur Laufzeit:
#     type(objekt).__name__ liefert den lesbaren Namen des Datentyps als String.
#
# ══════════════════════════════════════════════════════════════════════════════
