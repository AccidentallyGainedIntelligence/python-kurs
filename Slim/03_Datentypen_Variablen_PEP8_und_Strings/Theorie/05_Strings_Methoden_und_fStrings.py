"""Kapitel 03 – Grundlagen: Sequenzieller Datentyp String (Index, Methoden & f-Strings). (Slim)."""


mein_string = "Hallo Welt"
print("Erstes Zeichen [0]:", mein_string[0])
print("Zweites Zeichen [1]:", mein_string[1])
print("Letztes Zeichen [-1]:", mein_string[-1])
print("Vorletztes Zeichen [-2]:", mein_string[-2])
print("Länge mit len():", len(mein_string))
print("Letztes über len()-1:", mein_string[len(mein_string) - 1])

print("\nGroß/Klein:", mein_string.upper(), "|", mein_string.lower())
print("Normalisiert vergleichen:", "max Muster".lower() == "MAX MUSTER".lower())
print("Titel-Schreibweise:", "abc def ghi".title())

print("Ersetzt:", mein_string.replace("Hallo", "Tschüss"))
print("Original unverändert:", mein_string)

print("split():", mein_string.split())
print("join():", "-".join("abc"))

name = "Duc"
zahl = 3
pi = 3.141592654
print(f"\nHallo {name}! {zahl} Kaffee kosten {3.49 * zahl:.2f} € (Pi ≈ {pi:.2f}).")

print("Zeile 1\nZeile 2")
