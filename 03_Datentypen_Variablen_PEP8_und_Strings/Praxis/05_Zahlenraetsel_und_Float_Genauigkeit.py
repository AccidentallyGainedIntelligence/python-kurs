"""
Kapitel 03 – Praxisaufgabe: Zahlenrätsel und Fließkomma-Genauigkeit.

Zwei verblüffende Klassiker aus der Informatik:
1. Warum kommt beim Zahlenrätsel unabhängig von der Startzahl immer 5.0 heraus?
2. Warum ergibt 0.1 + 0.2 + 0.3 in Python 0.6000000000000001?
"""

# ------------------------------------------------------------------------------
# Teil 1: Das Zahlenrätsel (egal welche Startzahl – am Ende kommt IMMER 5.0!)
# Mathematische Erklärung: ((x * 2) + 10) / 2 - x = x + 5 - x = 5
# Praxisbeispiel: Werte schrittweise mit +=, /= und -= anzupassen passiert laufend in Abrechnungen –
# etwa wenn auf einen Nettobetrag Gebühren addiert, Raten geteilt und ein Gutschein abgezogen werden.
# ------------------------------------------------------------------------------
# Beliebige Startzahl als Ganzzahl (int) festlegen.
startzahl = 27  # Probier gern jede beliebige andere Zahl aus!
# Schritt 1: Startzahl verdoppeln (27 * 2 = 54) und in der Variable ergebnis speichern.
ergebnis = startzahl * 2
# Schritt 2: += 10 addiert 10 zum aktuellen Wert von ergebnis (54 + 10 = 64).
ergebnis += 10
# Schritt 3: /= 2 teilt den aktuellen Wert durch 2 (64 / 2 = 32.0).
# Durch das einfache / wird ergebnis ab hier automatisch eine Kommazahl (float).
ergebnis /= 2
# Schritt 4: -= startzahl zieht die ursprüngliche Startzahl wieder ab (32.0 - 27 = 5.0).
ergebnis -= startzahl
# Der f-String gibt Startzahl und Endergebnis gemeinsam aus.
print(f"Zahlenrätsel mit Startzahl {startzahl} -> Ergebnis: {ergebnis} (immer 5.0!)")

# ------------------------------------------------------------------------------
# Zusatz 2: Fließkomma-Ungenauigkeit (IEEE-754 Binärdarstellung)
# Computer rechnen intern im Binärsystem (nur 0 und 1).
# Manche Dezimalbrüche wie 0.1 oder 0.2 sind im Binärsystem unendlich lang
# (wie 1/3 = 0.3333... im Dezimalsystem), wodurch ganz hinten ein winziger Rundungsfehler entsteht.
# Praxisbeispiel: Wegen genau dieses Effekts rechnen Online-Shops, Kassen- und Banking-Systeme
# Geldbeträge intern oft in ganzen Cent (int) oder mit dem Modul Decimal, damit keine krummen
# Beträge wie 0.6000000000000001 Euro auf der Rechnung erscheinen.
# ------------------------------------------------------------------------------
# Direktes Addieren von Kommazahlen (float) zeigt die winzige Abweichung an der 16. Nachkommastelle.
print("\n0.1 + 0.2 + 0.3 =", 0.1 + 0.2 + 0.3)
# round(wert, 2) rundet das Ergebnis auf 2 Nachkommastellen und liefert das erwartete 0.6.
print("Sauber gerundet mit round(..., 2):", round(0.1 + 0.2 + 0.3, 2))
