"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · THEORIE 3
  NoneType: Wie wir "absichtlich noch kein Wert" sauber ausdrücken
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wofür der besondere Wert None (Typ NoneType) in Python dient.
  2. Klar unterscheiden, warum None weder False noch 0 noch ein leerer Text ""
     ist.
  3. Wissen, dass wir auf None immer mit "is None" prüfen und nicht mit None
     rechnen dürfen.

Stell dir vor, wir legen ein Kundenprofil an, aber das Feld "lieferdatum" ist
noch gar nicht bekannt. 0 wäre eine Zahl, "" wäre ein leerer Text — genau für
dieses "bewusst noch kein Wert" besitzt Python den eigenen Wert None:

  ┌────────┬──────────┬─────────────────────────────────────────────┐
  │ Wert   │ Typ      │ Bedeutung                                   │
  ├────────┼──────────┼─────────────────────────────────────────────┤
  │ None   │ NoneType │ Absichtlich kein Wert vorhanden             │
  │ False  │ bool     │ Konkreter Wahrheitswert "falsch"            │
  │ 0      │ int      │ Konkrete Zahl Null                          │
  │ ""     │ str      │ Vorhandener Text mit Länge 0                │
  └────────┴──────────┴─────────────────────────────────────────────┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  None       │ Ein spezielles Schlüsselwort für "kein Wert" (vergleichbar mit
             │ null in Java, C# oder SQL). Es gibt nur ein einziges None-Objekt.

  NoneType   │ Der eigenständige Datentyp, zu dem ausschließlich der Wert
             │ None gehört.

  is None    │ Die offizielle, PEP-8-konforme Prüfung auf None (Identitäts-
             │ prüfung statt == None).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR INITIALISIEREN EINE VARIABLE EXPLIZIT MIT None
# ──────────────────────────────────────────────────────────────────────────────
#  Wir legen x = None an und lassen uns Wert und Datentyp anzeigen.

x = None
print("Wert:", x, "| Typ:", type(x))


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR PRÜFEN, WOMIT None ÜBEREINSTIMMT — UND WOMIT NICHT
# ──────────────────────────────────────────────────────────────────────────────
#  Die Ausgaben zeigen es schwarz auf weiß: Nur None selbst ist gleich None.
#  Weder False noch 0 noch "" entsprechen None.
#  Wichtig: Mit None darf man niemals rechnen — ein Ausdruck wie x * 1 würde
#  sofort einen TypeError auslösen.

print("x is None: ", x is None)
print("x == None: ", x == None)
print("x == False:", x == False)
print("x == 0:    ", x == 0)
print('x == "":   ', x == "")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Bedeutung von None:
#     None ist die einzige Instanz des Datentyps NoneType und repräsentiert das
#     bewusste Fehlen eines Wertes (z. B. als Platzhalter oder Standard-
#     Rückgabewert von Funktionen ohne explizites return).
#
#  2. Abgrenzung zu anderen Werten:
#     None ist weder gleich False, noch gleich 0, noch gleich der leeren
#     Zeichenkette "". Arithmetische Operationen mit None führen zum TypeError.
#
#  3. Prüfungsstandard nach PEP 8:
#     Prüfungen auf None erfolgen immer über den Identitätsoperator:
#     "x is None" bzw. "x is not None".
#
# ══════════════════════════════════════════════════════════════════════════════
