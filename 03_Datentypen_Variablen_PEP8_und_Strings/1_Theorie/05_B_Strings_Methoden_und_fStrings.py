r"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · THEORIE 5
  Strings im Griff: Indexierung, String-Methoden und f-Strings
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Einzelne Zeichen einer Zeichenkette sicher über positive (ab 0) und
     negative Indizes (ab -1) ansprechen.
  2. Den Unterschied zwischen Funktion (len(text)) und Methode (text.upper())
     sowie die Unveränderlichkeit von Strings verstehen.
  3. Zentrale Methoden (.upper(), .lower(), .title(), .replace(), .split(),
     .join()) und f-Strings mit Nachkomma-Formatierung (:.2f) anwenden.

Stell dir vor, wir verarbeiten Kundennamen aus einem Webformular — mal alles
groß, mal alles klein — und geben am Ende eine sauber formatierte Rechnung aus.
Jede Zeichenkette liegt dabei als nummerierte Zeichenfolge im Speicher:

  Zeichen:        │  H  │  a  │  l  │  l  │  o  │     │  W  │  e  │  l  │  t  │
  Index (vorn):   │  0  │  1  │  2  │  3  │  4  │  5  │  6  │  7  │  8  │  9  │
  Index (hinten): │ -10 │ -9  │ -8  │ -7  │ -6  │ -5  │ -4  │ -3  │ -2  │ -1  │

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Index      │ Die Positionsnummer eines einzelnen Zeichens im Text. Python
             │ beginnt immer bei 0 zu zählen; -1 steht für das letzte Zeichen.

  Funktion   │ Steht eigenständig vor dem Wert in Klammern — z. B. len(text),
             │ um die Gesamtzahl der Zeichen (inklusive Leerzeichen) zu zählen.

  Methode    │ Hängt mit einem Punkt direkt am String-Objekt (z. B. text.upper()).
             │ Sie verändert NIE das Original, sondern liefert einen neuen String.

  immutable  │ Englisch für "unveränderlich": Bestehende Strings lassen sich
             │ nicht direkt umbauen — Änderungen erfordern eine Neuzuweisung.

  :.2f       │ Formatangabe innerhalb eines f-Strings: Stellt eine Zahl fest
             │ mit genau 2 Nachkommastellen dar (ideal für Euro-Beträge).
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR GREIFEN ÜBER INDIZES AUF EINZELNE ZEICHEN ZU
# ──────────────────────────────────────────────────────────────────────────────
#  Unser Text "Hallo Welt" hat 10 Zeichen (das Leerzeichen zählt mit!).
#  Deshalb laufen die Indizes von 0 bis 9 — und das letzte Zeichen erreichen
#  wir wahlweise kurz über [-1] oder rechnerisch über [len(mein_string) - 1].

mein_string = "Hallo Welt"
print("Erstes Zeichen [0]:", mein_string[0])
print("Zweites Zeichen [1]:", mein_string[1])
print("Letztes Zeichen [-1]:", mein_string[-1])
print("Vorletztes Zeichen [-2]:", mein_string[-2])
print("Länge mit len():", len(mein_string))
print("Letztes über len()-1:", mein_string[len(mein_string) - 1])


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR PROBIEREN DIE WICHTIGSTEN STRING-METHODEN AUS
# ──────────────────────────────────────────────────────────────────────────────
#  Mit .lower() normalisieren wir Eingaben, damit "max Muster" und "MAX MUSTER"
#  beim Vergleich als gleich erkannt werden. Achte auch auf .replace(): Der
#  Aufruf gibt einen neuen String zurück, während mein_string selbst unverändert
#  "Hallo Welt" bleibt!

print("\nGroß/Klein:", mein_string.upper(), "|", mein_string.lower())
print("Normalisiert vergleichen:", "max Muster".lower() == "MAX MUSTER".lower())
print("Titel-Schreibweise:", "abc def ghi".title())

print("Ersetzt:", mein_string.replace("Hallo", "Tschüss"))
print("Original unverändert:", mein_string)

#  .split() zerteilt einen Satz an den Leerzeichen in eine Liste von Wörtern,
#  und .join() klebt Elemente mit einem gewählten Trennzeichen wieder zusammen:
print("split():", mein_string.split())
print("join():", "-".join("abc"))


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR FORMATIEREN TEXTE UND ZAHLEN ELEGANT MIT f-STRINGS
# ──────────────────────────────────────────────────────────────────────────────
#  In einem f-String dürfen innerhalb von {} sogar kleine Rechnungen stehen.
#  Mit ":.2f" sorgen wir dafür, dass Euro-Beträge und Pi sauber mit genau
#  zwei Nachkommastellen erscheinen.

name = "Duc"
zahl = 3
pi = 3.141592654
print(f"\nHallo {name}! {zahl} Kaffee kosten {3.49 * zahl:.2f} € (Pi ≈ {pi:.2f}).")

print("Zeile 1\nZeile 2")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Sequenzieller Zugriff auf Strings:
#     Zeichenketten sind 0-basiert indiziert (0 bis len(s) - 1); negative
#     Indizes zählen vom Ende rückwärts (-1 ist das letzte Zeichen).
#
#  2. Funktion vs. Methode und Unveränderlichkeit (Immutability):
#     len(s) ist eine freie Funktion, s.upper() oder s.replace() sind Methoden
#     am str-Objekt. Da Strings unveränderlich (immutable) sind, geben alle
#     String-Methoden stets eine neue Zeichenkette zurück.
#
#  3. Zerlegen, Verbinden und Formatieren:
#     split() zerlegt eine Zeichenkette in eine Liste, sep.join(...) fügt
#     Teile wieder zusammen, und f-Strings (z. B. {wert:.2f}) erlauben direkte
#     Ausdrucksauswertung und Zahlenformatierung.
#
# ══════════════════════════════════════════════════════════════════════════════
