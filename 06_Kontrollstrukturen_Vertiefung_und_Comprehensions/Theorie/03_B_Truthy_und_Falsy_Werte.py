"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 06 · THEORIE 3
  Truthy und Falsy: Wie Python beliebige Werte in if-Bedingungen bewertet
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Alle wichtigen Falsy-Werte kennen, die Python in if/while automatisch als
     False interpretiert (None, 0, 0.0, "", [], {}, set(), False).
  2. Verstehen, warum idiomatischer Python-Code kurz "if warenkorb:" statt
     "if len(warenkorb) > 0:" schreibt.

Stell dir vor, wir prüfen in einer Web-App, ob ein Warenkorb Artikel enthält
oder ob ein Eingabefeld ausgefüllt wurde. Python erlaubt uns, das Objekt
direkt hinter "if" zu schreiben: Alles, was leer oder numerisch 0 ist, gilt
automatisch als falsch (falsy); alles andere als wahr (truthy).

Die beiden Gruppen auf einen Blick:

  ┌──────────────────────────────────┬──────────────────────────────────┐
  │ FALSY (wirken wie False)         │ TRUTHY (wirken wie True)         │
  ├──────────────────────────────────┼──────────────────────────────────┤
  │ None, False                      │ True                             │
  │ 0, 0.0                           │ jede Zahl != 0 (z. B. 42, -1)    │
  │ "", [], {}, set()  (alle leer!)  │ "Hallo", [1, 2, 3] (nicht leer!) │
  └──────────────────────────────────┴──────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Falsy      │ Ein Wert, der im booleschen Kontext (if / while) wie False
             │ ausgewertet wird – vor allem Nullen, None und leere Sammlungen.

  Truthy     │ Ein Wert, der im booleschen Kontext wie True ausgewertet wird –
             │ alle nicht-leeren Texte/Listen/Dicts und Zahlen ungleich 0.

  None       │ Pythons besonderer Wert für "kein Wert vorhanden" (Nichts).

  repr()     │ Eingebaute Funktion, die eine eindeutige Entwickler-Darstellung
             │ liefert: "" erscheint sichtbar als '' statt als unsichtbares Nichts.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR TESTEN ZWÖLF TYPISCHE WERTE DIREKT IN EINER if-BEDINGUNG
# ──────────────────────────────────────────────────────────────────────────────
#  Unsere Liste enthält zuerst alle klassischen Falsy-Werte und danach vier
#  typische Truthy-Werte. Mit repr(wert):12 richten wir die linke Spalte sauber
#  auf 12 Zeichen Breite aus, damit die Ergebnisse wie eine Tabelle aussehen.

beispiel_werte = [None, 0, 0.0, "", [], {}, set(), False, 42, "Hallo", [1, 2, 3], True]

for wert in beispiel_werte:
    if wert:
        status = "truthy (wahr)"
    else:
        status = "falsy (falsch)"
    print(f"{repr(wert):12} -> {status}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Implizite Wahrheitswert-Auswertung:
#     Jedes Python-Objekt besitzt einen booleschen Wahrheitswert (bool(wert)).
#     Leere Container ("", [], {}, set()), numerische Nullen (0, 0.0), None und
#     False sind falsy; alle übrigen Standardwerte sind truthy.
#
#  2. Achtung bei der Zahl 0 und Leerzeichen:
#     " " (ein Leerzeichen) ist NICHT leer und daher truthy! Und 0 ist falsy –
#     wenn 0 ein gültiger Wert ist, muss explizit "if wert is not None:" geprüft
#     werden statt nur "if wert:".
#
#  3. Lesbare Kurzprüfungen:
#     "if liste:" prüft idiomatisch auf nicht-leere Listen; "if not eingabe:"
#     erkennt leere Benutzereingaben sofort.
#
# ══════════════════════════════════════════════════════════════════════════════
