"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 08 · PRAXISAUFGABE 6
  Primzahl-Prüfung (`bool`) mit `for`-Schleife und Wurzelgrenze
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit `int(zahl ** 0.5) + 1` die obere Prüf-Grenze für eine `for`-Schleife
     kompakt berechnen.
  2. Mit dem Modulo-Operator `%` sofort erkennen, ob ein echter Teiler existiert.
  3. Prüffunktionen nach dem Muster `ist_...() -> bool` klar strukturieren.

Aufgabenstellung:
Schreibe eine Funktion, die prüft, ob eine übergebene ganze Zahl eine Primzahl
ist, und entsprechend `True` oder `False` zurückgibt.

Primzahlen spielen in der IT-Sicherheit (z. B. RSA-Verschlüsselung) und bei
Hash-Tabellen eine zentrale Rolle. Unser Ablauf prüft gezielt bis zur Wurzel:

  zahl = 25 ──▶ grenze = int(25 ** 0.5) + 1 = 6
                Teiler testen: 2, 3, 4, 5
                25 % 5 == 0  ──▶  sofort return False!

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  ** 0.5     │ Potenzieren mit `0.5` berechnet in Python die Quadratwurzel
             │ (ohne extra `math.sqrt` importieren zu müssen).

  int(...)   │ Schneidet bei positiven Kommazahlen die Nachkommastellen ab,
             │ damit `range(2, grenze)` eine gültige Ganzzahl erhält.

  % (Modulo) │ Gibt den Divisionsrest zurück; Rest `0` zeigt einen Teiler an.
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · PRIMZAHL-PRÜFUNG MIT `for`-SCHLEIFE
# ──────────────────────────────────────────────────────────────────────────────
#  Zahlen kleiner 2 schließen wir direkt aus. Für alle größeren Zahlen prüfen
#  wir die Teiler von `2` bis einschließlich `int(zahl ** 0.5)`. Bei `zahl = 2`
#  ist `range(2, 2)` leer, sodass die Funktion sauber `True` zurückliefert.

def ist_primzahl(zahl: int) -> bool:
    """Prüft, ob `zahl` eine Primzahl ist (nur durch 1 und sich selbst teilbar).

    >>> ist_primzahl(1)
    False
    >>> ist_primzahl(2)
    True
    >>> ist_primzahl(23)
    True
    >>> ist_primzahl(25)
    False
    """
    if zahl < 2:
        return False
    # Es genügt, Teiler bis zur Quadratwurzel von `zahl` zu prüfen.
    grenze = int(zahl ** 0.5) + 1
    for teiler in range(2, grenze):
        if zahl % teiler == 0:
            return False
    return True


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    for testwert in (0, 1, 2, 11, 15, 23, 25):
        print(f"{testwert:2d} -> Primzahl: {ist_primzahl(testwert)}")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Frühes Verlassen (Early Return):
#     Sobald ein Teiler gefunden ist (`zahl % teiler == 0`), beendet
#     `return False` die Funktion sofort – unnötige Durchläufe entfallen.
#
#  2. Wurzelgrenze inklusive:
#     Da `range()` exklusiv arbeitet, sorgt `+ 1` bei `int(zahl ** 0.5) + 1`
#     dafür, dass Quadratzahlen wie `25` (`5 * 5`) zuverlässig erkannt werden.
#
# ══════════════════════════════════════════════════════════════════════════════
