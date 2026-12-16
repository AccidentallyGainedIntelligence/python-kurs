"""Kapitel 04 · Theorie 4: Gleichheit (==), Identität (is) und Seiteneffekte bei Listen."""

# Gleichheit (==) prüft den Inhalt, Identität (is) prüft die Speicheradresse
liste1 = [1, 1.5, True, False, "Hallo"]
liste2 = [1, 1.5, True, False, "Hallo"]

print("Gleicher Inhalt (==):", liste1 == liste2)
print("Selbes Objekt im Speicher (is):", liste1 is liste2)
print("Typ:", type(liste1))
print("Speicheradresse id():", id(liste1), "| Hex:", hex(id(liste1)))

# Seiteneffekt: alias und liste1 verweisen auf dasselbe Objekt
alias = liste1
print("\nliste1 is alias:", liste1 is alias)
liste1[0] = None
print("Nach liste1[0] = None -> alias hat sich mitverändert:", alias)

# Drei sichere Wege für echte (flache) Kopien
basis = [1, 1.5, True, False, "Hallo"]
kopie_list = list(basis)
kopie_copy = basis.copy()
kopie_slice = basis[:]

basis[0] = 9999
print("\nGeänderte Basis:", basis)
print("kopie_list  (unverändert):", kopie_list)
print("kopie_copy  (unverändert):", kopie_copy)
print("kopie_slice (unverändert):", kopie_slice)
