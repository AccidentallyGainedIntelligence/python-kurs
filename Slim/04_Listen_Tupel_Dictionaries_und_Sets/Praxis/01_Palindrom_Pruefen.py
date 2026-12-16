"""Kapitel 04 – Praxisaufgabe: Palindrom-Prüfung (True oder False). (Slim)."""


eingabe = input("Gib ein Wort ein (z. B. Radar): ").strip()

klein = eingabe.lower()

ist_palindrom = klein == klein[::-1]

print(ist_palindrom)
