"""Kapitel 04 · Praxis 1: Palindrom-Prüfung per Slicing ([::-1])."""

# Benutzereingabe bereinigen und in Kleinbuchstaben normalisieren
eingabe = input("Gib ein Wort ein (z. B. Radar): ").strip()
klein = eingabe.lower()

# Vorwärts mit Rückwärts ([::-1]) vergleichen -> True oder False
ist_palindrom = klein == klein[::-1]
print(ist_palindrom)
