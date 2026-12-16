"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · PRAXIS 2
  Celsius in Fahrenheit und Speichergrößen (MB vs. MiB) umrechnen
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Eine Temperatur von Grad Celsius über die Standardformel in Grad
     Fahrenheit umrechnen und gerundet ausgeben.
  2. Den Unterschied zwischen dezimalen (MB, Faktor 1000) und binären
     Speichergrößen (MiB, Faktor 1024) rechnerisch nachvollziehen.
  3. Große Zahlen mit Unterstrichen (18_250_000) lesbar schreiben und mit
     deutschen Tausenderpunkten ausgeben.

Stell dir vor, wir kaufen eine neue 1-TB-Festplatte — und im Betriebssystem
werden plötzlich nur rund 931 GiB angezeigt. Genau dieser Unterschied steckt
zwischen der dezimalen 1000er- und der binären 1024er-Umrechnung:

  18.250.000 KB
     ├──►  ÷ 1000  ──►  18250.0  MB   (Dezimalpräfix / SI-System)
     └──►  ÷ 1024  ──►  17822.27 MiB  (Binärpräfix / IEC-System)

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  MB vs. MiB │ MB (Megabyte) rechnet dezimal mit 1000er-Schritten (Hersteller).
             │ MiB (Mebibyte) rechnet binär mit 1024er-Schritten (2 ** 10).

  18_250_000 │ Unterstriche in Zahlen sind eine reine Lesehilfe im Code;
             │ Python speichert intern ganz normal die Ganzzahl 18250000.

  {wert:,}   │ Formatierungs-Zusatz im f-String: Fügt englische Tausender-
             │ kommas ein, die wir mit .replace(",", ".") in Punkte tauschen.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR RECHNEN GRAD CELSIUS IN GRAD FAHRENHEIT UM
# ──────────────────────────────────────────────────────────────────────────────
#  Die Umrechnungsformel lautet: Fahrenheit = (Celsius * 9 / 5) + 32.
#  Mit round(..., 2) halten wir die Ausgabe sauber auf zwei Nachkommastellen.

grad_in_celsius = 24.0
grad_in_fahrenheit = round((grad_in_celsius * 9 / 5) + 32, 2)
print(f"{grad_in_celsius} °C entsprechen {grad_in_fahrenheit} °F")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR VERGLEICHEN DEZIMALE (MB) UND BINÄRE (MiB) SPEICHERGRÖSSEN
# ──────────────────────────────────────────────────────────────────────────────
#  Wir teilen dieselbe Kilobyte-Menge einmal durch 1000 (MB) und einmal durch
#  1024 (MiB). Bei der Ausgabe formatieren wir die Ausgangszahl mit Tausender-
#  trennzeichen und tauschen die englischen Kommas gegen deutsche Punkte.

speicher_in_KB = 18_250_000

speicher_in_MB = speicher_in_KB / 1000
speicher_in_MiB = speicher_in_KB / 1024

print(f"\nSpeicher: {speicher_in_KB:,} KB".replace(",", "."))
print(f"-> in MB  (÷ 1000): {round(speicher_in_MB, 2)} MB")
print(f"-> in MiB (÷ 1024): {round(speicher_in_MiB, 2)} MiB")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Dezimalpräfixe (SI) vs. Binärpräfixe (IEC):
#     Dezimalpräfixe (KB, MB, GB) basieren auf Potenzen von 10 (Faktor 1000);
#     Binärpräfixe (KiB, MiB, GiB) basieren auf Zweierpotenzen (Faktor 1024).
#
#  2. Zahlenformatierung in f-Strings:
#     Mit {zahl:,} erzeugt Python Tausendertrennzeichen; durch anschließendes
#     .replace(",", ".") entsteht die im Deutschen übliche Punkt-Notation.
#
#  3. Lesbare Literale mit Unterstrich:
#     Unterstriche in Ganzzahl- oder Float-Literalen (z. B. 18_250_000) dienen
#     ausschließlich der Lesbarkeit und verändern weder Wert noch Datentyp.
#
# ══════════════════════════════════════════════════════════════════════════════
