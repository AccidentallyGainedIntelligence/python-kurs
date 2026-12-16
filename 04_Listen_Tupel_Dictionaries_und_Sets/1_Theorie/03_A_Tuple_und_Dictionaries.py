"""Kapitel 04 · Theorie 3: Tupel (unveränderlich) und Dictionaries (Schlüssel-Wert-Paare)."""

# Teil 1: Tupel, 1-Element-Tupel mit Komma, Unpacking und Verschachtelung
mein_tup = (1, 2, "a", "b", True)
print("Tuple-Element [0]:", mein_tup[0])

einzel_tup = (1,)
print("Typ von (1,):", type(einzel_tup))

a, b = 1, 2
print("Unpacking a, b:", a, b)

t1 = (1, 2)
t2 = (3, 4)
zusammen = t1 + t2
print("Verbundener Tuple:", zusammen)
print("Wiederholt (* 3):", zusammen * 3)
print("Tuple -> Liste -> Tuple:", tuple(list(zusammen)))

komplex = ("Orange", [10, 20, 30], (5, 15, 25))
print("Wert 20 aus innerer Liste [1][1]:", komplex[1][1])
print("Wert 15 aus innerem Tuple [2][1]:", komplex[2][1])

# Teil 2: Dictionaries anlegen, ändern, auslesen und sicher kopieren
mein_dict = {"Schlüssel": "Wert", 1: 1.5, True: False}
print("\nDictionary:", type(mein_dict), mein_dict)
print('Wert für "Schlüssel":', mein_dict["Schlüssel"])

mein_dict["Schlüssel"] = 100
mein_dict["neu"] = "Hallo"
mein_dict.update({3: "z"})
print("Nach Änderungen:", mein_dict)

entfernt = mein_dict.pop(1)
print("Mit pop(1) entfernt:", entfernt, "| Rest:", mein_dict)

print("keys():", list(mein_dict.keys()))
print("values():", list(mein_dict.values()))
print("items():", list(mein_dict.items()))

print('get("fehlt"):', mein_dict.get("fehlt"))
print('get("fehlt", "Gibt es nicht"):', mein_dict.get("fehlt", "Gibt es nicht"))

paare = [[1, "Hans"], [3, "Peter"], [4, "Rainer"]]
namen_dict = dict(paare)
print("dict() aus 2D-Liste:", namen_dict)

columns = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}
print('Spalte "e" hat den Index:', columns["e"])

original = {"Name": "Anna", "Punkte": 10}
alias = original
kopie = original.copy()
original["Punkte"] = 99
print("\noriginal:", original, "| alias (mitgeändert!):", alias, "| kopie (unverändert):", kopie)
