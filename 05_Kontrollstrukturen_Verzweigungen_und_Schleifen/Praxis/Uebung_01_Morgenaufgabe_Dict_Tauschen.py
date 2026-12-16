"""
Kapitel 05 – Übung: Schlüssel und Werte in einem Dictionary vertauschen.

Aufgabe:
Aus einem Dictionary mit eindeutigen Werten ein neues Dictionary erzeugen,
in dem bisherige Werte als Schlüssel und bisherige Schlüssel als Werte dienen.

Beispiel:
d = {'x': 10, 'y': 20, 'z': 30}
Erwartete Ausgabe: {10: 'x', 20: 'y', 30: 'z'}
"""

# Praxisbeispiel: Rückwärtssuche in einer Übersetzungstabelle (z. B. Deutsch -> Englisch zu Englisch -> Deutsch umdrehen)
# oder in einer Web-App eine Zuordnung Benutzername -> Benutzer-ID umdrehen, um anhand einer ID schnell den Namen zu finden.
# Voraussetzung in der Praxis: Jeder Wert muss eindeutig sein, sonst überschreiben sich doppelte Schlüssel.

# Ausgangs-Dictionary: Jeder Schlüssel (links vom Doppelpunkt) verweist auf einen Wert (rechts).
d = {"x": 10, "y": 20, "z": 30}

# --- Lösung 1: Mit klassischer for-Schleife (schrittweise und leicht nachvollziehbar) ---
# Zuerst ein neues, leeres Dictionary anlegen, in dem die vertauschten Paare gespeichert werden.
vertauscht = {}

# d.items() liefert bei jedem Durchlauf ein Paar aus (schluessel, wert), z. B. ("x", 10).
for schluessel, wert in d.items():
    # Den bisherigen Wert als neuen Schlüssel verwenden und den bisherigen Schlüssel als Wert speichern.
    # Beispiel: Aus "x": 10 wird vertauscht[10] = "x".
    vertauscht[wert] = schluessel

# Original-Dictionary und vertauschtes Ergebnis auf der Konsole ausgeben.
print("Original:  ", d)
print("Vertauscht:", vertauscht)

# --- Lösung 2: Kompakte Alternative als Dictionary Comprehension ---
# Macht exakt dasselbe wie die Schleife oben, aber in einer einzigen Zeile:
# Für jedes Paar (schluessel, wert) aus d.items() wird sofort der Eintrag wert: schluessel erzeugt.
vertauscht_kurz = {wert: schluessel for schluessel, wert in d.items()}
print("Kurzform:  ", vertauscht_kurz)
