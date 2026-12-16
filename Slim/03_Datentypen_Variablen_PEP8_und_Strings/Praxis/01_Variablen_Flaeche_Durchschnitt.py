"""Kapitel 03 – Praxisaufgabe: Basis-Datentypen, Rechteckfläche und Durchschnitt. (Slim)."""


name = "Lukas"
alter = 31
grad_in_celsius = 19.5
ist_aktiv = True

print("=== Basis-Variablen ===")
print(f"Name: {name} | Alter: {alter} | Temperatur: {grad_in_celsius} °C | Aktiv: {ist_aktiv}")

breite = 84.60
laenge = 152.25
flaeche = round(breite * laenge, 2)
print(f"\nFläche ({breite} * {laenge}): {flaeche}")

z1, z2, z3 = 2.45, 3.18, 4.06
durchschnitt = round((z1 + z2 + z3) / 3, 2)
print(f"Durchschnitt von {z1}, {z2}, {z3}: {durchschnitt}")
