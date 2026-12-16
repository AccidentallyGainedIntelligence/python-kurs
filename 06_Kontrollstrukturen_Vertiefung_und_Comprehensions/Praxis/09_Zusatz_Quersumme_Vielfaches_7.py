"""
Kapitel 06 – Vertiefung: Zahlen mit durch 7 teilbarer Quersumme (10 bis 500).

Aufgabe:
Alle Zahlen im Bereich von 10 bis einschließlich 500 ermitteln, deren Quersumme
ohne Rest durch 7 teilbar ist, und das Ergebnis sowohl als klassische Schleife
als auch als List Comprehension umsetzen.
"""

# Praxisbeispiel: Wie bei der Prüfziffern-Kontrolle in Bank- oder Logistiksystemen
# (z. B. IBAN, Kundennummern, Paket-Barcodes), bei denen aus den einzelnen Ziffern
# eine Prüfsumme gebildet und per Modulo-Rest validiert wird.

# --- Variante 1: Langform mit for-Schleifen ---
ergebnis_lang = []
for zahl in range(10, 501):
    # Quersumme berechnen: Zahl in Text umwandeln, jede Ziffer in int umwandeln und addieren
    quersumme = 0
    for ziffer in str(zahl):
        quersumme += int(ziffer)

    # Prüfen, ob die Quersumme ohne Rest durch 7 teilbar ist
    if quersumme % 7 == 0:
        ergebnis_lang.append(zahl)

# --- Variante 2: Kurzform als List Comprehension ---
# Macht exakt dasselbe in einer kompakten Zeile mit sum(...)
ergebnis_kurz = [
    zahl
    for zahl in range(10, 501)
    if sum(int(ziffer) for ziffer in str(zahl)) % 7 == 0
]

print("Anzahl Treffer (Langform):", len(ergebnis_lang))
print("Anzahl Treffer (Kurzform):", len(ergebnis_kurz))
print("Beide Listen identisch?:", ergebnis_lang == ergebnis_kurz)
print("Erste 15 Treffer:", ergebnis_kurz[:15])
print("Letzte 10 Treffer:", ergebnis_kurz[-10:])
