"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 09 · PRAXISAUFGABE 6
  Alle Permutationen einer Zeichenkette rekursiv bestimmen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Das Teile-und-Herrsche-Prinzip auf Permutationen anwenden: ein Zeichen
     vorne festsetzen, den Rest rekursiv durchmischen.
  2. Mit String-Slicing (`text[:index] + text[index + 1 :]`) sauber genau ein
     Zeichen aus der Zeichenkette herausnehmen.

Aufgabenstellung:
Implementiere eine rekursive Funktion, die sämtliche möglichen Anordnungen
(Permutationen) der Zeichen einer übergebenen Zeichenkette bestimmt (z. B.
für `"xyz"` alle sechs Kombinationen).

So zerlegt unsere Rekursion `"xyz"` in drei kleinere Teilprobleme (`3! = 6`):

  "xyz" ──┬── "x" + permutationen("yz")  ──▶  "xyz", "xzy"
          ├── "y" + permutationen("xz")  ──▶  "yxz", "yzx"
          └── "z" + permutationen("xy")  ──▶  "zxy", "zyx"

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Permutation│ Eine mögliche Reihenfolge (Anordnung) aller gegebenen Zeichen –
             │ bei `n` verschiedenen Zeichen gibt es genau `n!` Permutationen.

  Slicing    │ Teilbereich eines Strings: `text[:index]` nimmt alles vor
             │ `index`, `text[index + 1 :]` alles dahinter.

  Basisfall  │ `if len(text) <= 1: return [text]` – ein einzelnes Zeichen
             │ (oder leerer Text) hat genau eine mögliche Reihenfolge.

Automatische Beispieltests (Doctests):
>>> permutationen("")
['']
>>> permutationen("x")
['x']
>>> permutationen("xy")
['xy', 'yx']
>>> permutationen("xyz")
['xyz', 'xzy', 'yxz', 'yzx', 'zxy', 'zyx']
"""


# ──────────────────────────────────────────────────────────────────────────────
#  1 · REKURSIVE PERMUTATIONS-FUNKTION
# ──────────────────────────────────────────────────────────────────────────────
#  In jeder Ebene wählen wir per `enumerate(text)` jedes Zeichen einmal als
#  Startzeichen, bilden `rest` ohne dieses Zeichen und kombinieren es mit allen
#  rekursiv erzeugten Teil-Permutationen.

def permutationen(text: str) -> list[str]:
    """Berechnet rekursiv alle möglichen Zeichen-Reihenfolgen von `text`."""
    # Basisfall: ein einzelnes Zeichen (oder leerer Text) lässt sich nicht weiter umstellen
    if len(text) <= 1:
        return [text]

    ergebnis: list[str] = []
    # Jedes Zeichen einmal als Startzeichen wählen und Rest rekursiv durchmischen
    for index, zeichen in enumerate(text):
        rest = text[:index] + text[index + 1 :]
        for rest_perm in permutationen(rest):
            ergebnis.append(zeichen + rest_perm)
    return ergebnis


# ──────────────────────────────────────────────────────────────────────────────
#  2 · LIVE-TEST IM TERMINAL
# ──────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import doctest

    doctest.testmod(verbose=False)
    print("=== Aufgabe 6: Rekursive Permutationen ===")
    print('permutationen("xyz") =', permutationen("xyz"))


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Rekursive Problemzerlegung:
#     Jeder rekursive Aufruf verkürzt `text` um genau 1 Zeichen und nähert sich
#     dadurch garantiert dem Basisfall `len(text) <= 1`.
#
#  2. Kombinatorisches Wachstum (`n!`):
#     Die Anzahl der Permutationen wächst mit der Fakultät (`3! = 6`, `5! = 120`,
#     `8! = 40.320`) – bei längeren Texten steigt der Speicherbedarf sehr stark.
#
# ══════════════════════════════════════════════════════════════════════════════
