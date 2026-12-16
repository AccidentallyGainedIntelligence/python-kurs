"""Kapitel 04 · Theorie 1: Slicing ([start:stop:step]) bei Strings und Listen."""

# String-Slicing und Palindrom-Prüfung
wort = "Programmieren"
print("Erste 5 Zeichen [:5]:", wort[:5])
print("Ab Index 5 [5:]:", wort[5:])
print("Ausschnitt 'Hallo'[1:4]:", "Hallo"[1:4])
print("Jedes 2. Zeichen [::2]:", wort[::2])
print("Komplett rückwärts [::-1]:", wort[::-1])

testwort = "Anna"
ist_palindrom = testwort.lower() == testwort.lower()[::-1]
print(f"Ist '{testwort}' ein Palindrom? -> {ist_palindrom}")

# Listen-Slicing: Ausschnitte, Schrittweite und Rückwärts-Durchlauf
zahlen = [9, 0, -1, 7, 1, 2, 5, 3, 7, 2, 54, 66, 77, 12, 17]
print("\nListe komplett:", zahlen)
print("Index 2 bis 8 [2:9]:", zahlen[2:9])
print("Vom Anfang bis Index 8 [:9]:", zahlen[:9])
print("Ab Index 5 bis Ende [5:]:", zahlen[5:])
print("Index 2 bis 9 in 2er-Schritten [2:10:2]:", zahlen[2:10:2])
print("Rückwärts von Index 10 bis 3 [10:2:-1]:", zahlen[10:2:-1])

# Flache Kopie mit [:] sortieren und mit [::-1] umdrehen
kopie = zahlen[:]
kopie.sort()
print("Aufsteigend sortiert:", kopie)
print("Absteigend per [::-1]:", kopie[::-1])

# Jedes zweite Element auswählen und aufsummieren
beispiel = [10, 20, 30, 40, 50, 60]
print("\nJedes zweite Element [::2]:", beispiel[::2])
print("Summe davon mit sum():", sum(beispiel[::2]))
