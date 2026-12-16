"""
Kapitel 04 – Übung: Erstes und letztes Listenelement auslesen.

Aufgabe:
Aus einer Liste mit fünf Ganzzahlen das erste Element über Index 0 und das
letzte Element über den negativen Index -1 abrufen und ausgeben.
"""

# Liste mit fünf ganzen Zahlen (Integers).
# Jedes Element hat einen Index (Positionsnummer). Python beginnt bei 0 zu zählen:
# Index 0 ist 14, Index 1 ist 28, Index 2 ist 37, Index 3 ist 64, Index 4 ist 88.
zahlen = [14, 28, 37, 64, 88]

# Gibt die gesamte Liste unverändert aus.
print("Liste:", zahlen)

# zahlen[0] greift auf das Element am Index 0 zu, also das erste Element (14).
# Praxisbeispiel: In einer Suchmaschine oder Musik-Playlist holt [0] immer den ersten Suchtreffer bzw. den ersten Song.
print("Erstes Element [0]:", zahlen[0])

# Negative Indizes zählen vom Ende der Liste rückwärts.
# zahlen[-1] liefert immer das letzte Element (hier: 88), unabhängig von der Listenlänge.
# Praxisbeispiel: In einer Messenger-App (wie WhatsApp) oder auf einem Kontoauszug liefert [-1] sofort die neueste Nachricht bzw. die letzte Buchung.
print("Letztes Element [-1]:", zahlen[-1])
