"""
Kapitel 04 – Grundlagen: Gleichheit (==) vs. Identität (is), 4 Elemente einer Variable & Seiteneffekte.

Jede Variable in Python besteht aus 4 Elementen:
1. Name            -> vom Programmierer gewählt
2. Wert            -> vom Programmierer zugewiesen
3. Datentyp        -> von Python vergeben, sichtbar mit type()
4. Speicheradresse -> von Python vergeben, sichtbar mit id() / hex(id())

Wichtig bei veränderbaren Datentypen (z. B. Listen, Dictionaries):
- liste2 = liste1 kopiert NICHT die Liste, sondern nur den Verweis (Referenz) auf dieselbe Liste.
- Änderungen an liste1 verändern dann ungewollt auch liste2 (= Seiteneffekt).
- Sichere Kopien: list(liste1), liste1.copy() oder Slicing liste1[:].
"""

# 1. Gleichheit (==) vs. Identität (is)
liste1 = [1, 1.5, True, False, "Hallo"]
liste2 = [1, 1.5, True, False, "Hallo"]

print("Gleicher Inhalt (==):", liste1 == liste2)  # True
print("Selbes Objekt im Speicher (is):", liste1 is liste2)  # False
print("Typ:", type(liste1))
print("Speicheradresse id():", id(liste1), "| Hex:", hex(id(liste1)))

# 2. Seiteneffekt durch Zuweisung derselben Referenz
alias = liste1  # Beide Variablen zeigen auf dieselbe Speicheradresse!
print("\nliste1 is alias:", liste1 is alias)  # True
liste1[0] = None
print("Nach liste1[0] = None -> alias hat sich mitverändert:", alias)

# 3. Seiteneffekte vermeiden durch echte Kopien
basis = [1, 1.5, True, False, "Hallo"]
kopie_list = list(basis)
kopie_copy = basis.copy()
kopie_slice = basis[:]

basis[0] = 9999
print("\nGeänderte Basis:", basis)
print("kopie_list  (unverändert):", kopie_list)
print("kopie_copy  (unverändert):", kopie_copy)
print("kopie_slice (unverändert):", kopie_slice)
