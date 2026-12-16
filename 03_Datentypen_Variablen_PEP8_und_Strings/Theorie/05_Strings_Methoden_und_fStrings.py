"""
Kapitel 03 – Grundlagen: Sequenzieller Datentyp String (Index, Methoden & f-Strings).

Grundprinzipien:
- Jeder Text (String) ist eine Sequenz aus einzelnen Zeichen mit Index ab 0.
- Funktionen (z. B. len(text)) stehen allein; Methoden (z. B. text.upper())
  hängen mit einem Punkt direkt an einem Objekt.
- String-Methoden verändern NIE das Original, sondern geben einen neuen String zurück.
"""

# ------------------------------------------------------------------------------
# 1. Indexierung (positiv von vorn ab 0, negativ von hinten ab -1)
# ------------------------------------------------------------------------------
mein_string = "Hallo Welt"
print("Erstes Zeichen [0]:", mein_string[0])
print("Zweites Zeichen [1]:", mein_string[1])
print("Letztes Zeichen [-1]:", mein_string[-1])
print("Vorletztes Zeichen [-2]:", mein_string[-2])
print("Länge mit len():", len(mein_string))  # 10 Zeichen -> Indizes 0 bis 9
print("Letztes über len()-1:", mein_string[len(mein_string) - 1])

# ------------------------------------------------------------------------------
# 2. Wichtige String-Methoden
# ------------------------------------------------------------------------------
print("\nGroß/Klein:", mein_string.upper(), "|", mein_string.lower())
print("Normalisiert vergleichen:", "max Muster".lower() == "MAX MUSTER".lower())
print("Titel-Schreibweise:", "abc def ghi".title())

# .replace() ändert NICHT das Original – für dauerhafte Änderung neu zuweisen:
print("Ersetzt:", mein_string.replace("Hallo", "Tschüss"))
print("Original unverändert:", mein_string)

# .split() zerlegt am Leerzeichen in eine Liste; .join() klebt mit Trenner zusammen:
print("split():", mein_string.split())
print("join():", "-".join("abc"))  # "a-b-c"

# ------------------------------------------------------------------------------
# 3. f-Strings (formatierte Strings) & Multiline-Strings
# ------------------------------------------------------------------------------
name = "Duc"
zahl = 3
pi = 3.141592654
print(f"\nHallo {name}! {zahl} Kaffee kosten {3.49 * zahl:.2f} € (Pi ≈ {pi:.2f}).")

# Mehrzeiliger Text mit """...""" oder Zeilenumbruch \n:
print("Zeile 1\nZeile 2")
