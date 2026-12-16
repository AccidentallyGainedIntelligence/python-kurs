"""Hilfsmodul für Python Lab Aufgabe 105 (Eigenes Modul importieren)."""

# Dieses Modul enthält zwei Hilfsfunktionen für ein Spiel-Punktesystem.
# Es wird nicht direkt ausgeführt, sondern von einer anderen Python-Datei
# mit "import gamestats" eingebunden und dort verwendet.
# Praxisbeispiel: In echten Softwareprojekten lagert man Rechenlogik in eigene Module aus
# (z. B. Rabatt-Berechnung in einem Online-Shop oder Punkte-Logik in einer Spiele-App),
# damit mehrere Programmteile dieselben Funktionen ohne Kopieren nutzen können.


# Funktion 1: Berechnet aus den Erfahrungspunkten (xp) das zugehörige Level.
# Parameter "xp": eine ganze Zahl (int), z. B. 0, 250 oder 1200.
# Praxisbeispiel: Erfahrungspunkte-Stufen funktionieren genau wie in Rollenspielen oder
# Lern-Apps wie Duolingo: Alle 100 gesammelten Punkte steigt man eine Stufe auf, und
# max(1, ...) stellt sicher, dass neue Nutzer immer mindestens auf Level 1 starten.
def level_for_xp(xp):
    # "xp // 100" ist eine Ganzzahldivision: Es wird durch 100 geteilt und
    # der Nachkomma-Rest abgeschnitten (z. B. 250 // 100 ergibt 2).
    # "max(1, ...)" stellt sicher, dass das Ergebnis niemals kleiner als 1 ist
    # (auch bei 0 oder negativen Erfahrungspunkten bleibt man mindestens Level 1).
    return max(1, xp // 100)


# Funktion 2: Ordnet einem Level (ganze Zahl) eine Rang-Bezeichnung als Text (String) zu.
# Praxisbeispiel: Solche Rangstufen kennt man aus Bonus- und Vielfliegerprogrammen (Bronze,
# Silber, Gold) oder Multiplayer-Spielen: Ab einem festen Schwellenwert wird automatisch der
# nächsthöhere Status angezeigt.
def rank_name(level):
    # Verzweigung 1: Ab Level 10 oder höher gibt die Funktion sofort "Legende" zurück
    # und beendet den Funktionsaufruf über "return".
    if level >= 10:
        return "Legende"
    # Verzweigung 2: Diese Zeile wird nur erreicht, wenn das Level unter 10 liegt.
    # Ist das Level mindestens 5 (also 5 bis 9), wird "Veteran" zurückgegeben.
    if level >= 5:
        return "Veteran"
    # Standard-Rückgabe: Wenn keine der oberen Bedingungen zutrifft (Level unter 5),
    # liefert die Funktion den Rang "Neuling" zurück.
    return "Neuling"
