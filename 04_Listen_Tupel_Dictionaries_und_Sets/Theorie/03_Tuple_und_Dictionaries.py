"""
Kapitel 04 – Grundlagen: Tuple (unveränderliche Sammlung) und Dictionaries (Schlüssel -> Wert).

- Tuple (...): Wie eine Liste, aber NICHT veränderbar (immutable) – ideal für feste Werte.
  Python erkennt einen Tuple am Komma, z. B. (1,) für einen 1-Element-Tuple.
- Dictionary {schluessel: wert}: Wie ein Wörterbuch (in anderen Sprachen „Map“ / JSON) –
  Werte werden über selbst gewählte Schlüssel statt über numerische Indizes angesprochen.
"""

# --- TEIL 1: TUPLES ---
mein_tup = (1, 2, "a", "b", True)
print("Tuple-Element [0]:", mein_tup[0])
# mein_tup[0] = 99  # TypeError: Tuples sind unveränderbar!

# 1-Element-Tuple braucht ein Komma!
einzel_tup = (1,)
print("Typ von (1,):", type(einzel_tup))

# Tuple Unpacking (Mehrfachzuweisung von Variablen)
a, b = 1, 2  # entspricht (a, b) = (1, 2)
print("Unpacking a, b:", a, b)

# Konvertierung, Verkettung (+) und Wiederholung (*)
t1 = (1, 2)
t2 = (3, 4)
zusammen = t1 + t2
print("Verbundener Tuple:", zusammen)
print("Wiederholt (* 3):", zusammen * 3)
print("Tuple -> Liste -> Tuple:", tuple(list(zusammen)))

# Verschachtelte Tuple (wie ein Schrank mit Schubladen)
komplex = ("Orange", [10, 20, 30], (5, 15, 25))
print("Wert 20 aus innerer Liste [1][1]:", komplex[1][1])
print("Wert 15 aus innerem Tuple [2][1]:", komplex[2][1])


# --- TEIL 2: DICTIONARIES ---
mein_dict = {"Schlüssel": "Wert", 1: 1.5, True: False}
print("\nDictionary:", type(mein_dict), mein_dict)
print('Wert für "Schlüssel":', mein_dict["Schlüssel"])

# Wert ändern und neuen Schlüssel anlegen
mein_dict["Schlüssel"] = 100
mein_dict["neu"] = "Hallo"
mein_dict.update({3: "z"})
print("Nach Änderungen:", mein_dict)

# Entfernen mit pop(schluessel)
entfernt = mein_dict.pop(1)
print("Mit pop(1) entfernt:", entfernt, "| Rest:", mein_dict)

# Schlüssel, Werte und Paare auslesen
print("keys():", list(mein_dict.keys()))
print("values():", list(mein_dict.values()))
print("items():", list(mein_dict.items()))

# Sicheres Auslesen mit get() (verhindert KeyError, wenn Schlüssel fehlt)
print('get("fehlt"):', mein_dict.get("fehlt"))  # None
print('get("fehlt", "Gibt es nicht"):', mein_dict.get("fehlt", "Gibt es nicht"))

# Aus 2D-Liste mit 2er-Paaren ein Dictionary bauen
paare = [[1, "Hans"], [3, "Peter"], [4, "Rainer"]]
namen_dict = dict(paare)
print("dict() aus 2D-Liste:", namen_dict)

# Schach-Spalten Beispiel: Buchstabe -> Spaltennummer
columns = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}
print('Spalte "e" hat den Index:', columns["e"])  # 4

# Seiteneffekte bei Dictionaries vermeiden (genau wie bei Listen!)
original = {"Name": "Anna", "Punkte": 10}
alias = original         # KEINE Kopie – zeigt auf dasselbe Dictionary!
kopie = original.copy()  # echte Kopie (alternativ: dict(original))
original["Punkte"] = 99
print("\noriginal:", original, "| alias (mitgeändert!):", alias, "| kopie (unverändert):", kopie)
