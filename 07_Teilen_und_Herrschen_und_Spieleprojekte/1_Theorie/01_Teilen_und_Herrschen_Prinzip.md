# Kapitel 07 – Theorie: Das Teilen-und-Herrschen-Prinzip

## Grundidee

Statt ein größeres Programm in einem einzigen unübersichtlichen Block zu schreiben, zerlegt man das Gesamtproblem in **kleine, unabhängige Teilprobleme**, löst jedes Teilproblem sauber für sich und setzt die Teillösungen am Ende zusammen.

## Anwendung am Projekt „Galgenraten“

1. **Teilproblem 1 – Initialisierung:**
   - Zufälliges Wort aus einer Wortliste bestimmen und mit `.lower()` normalisieren.
   - Leere Listen für `korrekt_geraten` und `inkorrekt_geraten` sowie Startwert für `anzahl_leben` anlegen.
2. **Teilproblem 2 – Eingabe verarbeiten:**
   - Prüfen, ob die Eingabe leer ist (`if not eingabe`), ein ganzes Wort (`len(eingabe) > 1`), ein bereits geratener Buchstabe (`in`) oder ein neuer einzelner Buchstabe ist.
   - Treffer in `korrekt_geraten` speichern oder bei Fehler `anzahl_leben` um 1 verringern.
3. **Teilproblem 3 – Spielzustand prüfen:**
   - **Gewonnen:** Alle Buchstaben des gesuchten Wortes sind in `korrekt_geraten` enthalten (oder das ganze Wort wurde direkt erraten).
   - **Verloren:** `anzahl_leben == 0`.
