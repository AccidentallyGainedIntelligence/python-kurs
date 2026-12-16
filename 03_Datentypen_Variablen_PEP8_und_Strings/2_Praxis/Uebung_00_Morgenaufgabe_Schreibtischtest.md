# Kapitel 03 – Übung: Schreibtischtest und Fehleranalyse (Grundlagen)

Themenschwerpunkt: Algorithmen, Programmablauf & Codeanalyse (Python)

**Szenario:** Vor dem produktiven Einsatz eines kleinen Abrechnungs- und Kalkulationsmoduls sollen zwei Python-Skripte manuell per Schreibtischtest nachvollzogen und auf logische Fehler geprüft werden.

---

## Aufgabe 1: Schreibtischtest einer Projektkalkulation

```python
# Parameter der Berechnung (4 Variablen)
grundpreis = 150
anzahl_stunden = 6
rabatt_prozent = 20
teamgroesse = 4

# 1. Zwischensumme aus Grundpreis + Stundenkosten (Punkt vor Strich)
zwischensumme = grundpreis + anzahl_stunden * 50

# 2. Rabattbetrag und Preis nach Rabatt
rabatt_betrag = zwischensumme * rabatt_prozent / 100
endpreis = zwischensumme - rabatt_betrag

# 3. Gleichmäßige Aufteilung auf das Team (Ganzzahldivision und Rest)
anteil_pro_person = endpreis // teamgroesse
rest_euro = endpreis % teamgroesse

print("Zwischensumme:", zwischensumme)
print("Rabattbetrag:", rabatt_betrag)
print("Endpreis:", endpreis)
print("Anteil pro Person:", anteil_pro_person)
print("Restbetrag:", rest_euro)
```

### Musterlösung: Vollständige Trace-Tabelle

| Schritt / Zeile | `zwischensumme` | `rabatt_betrag` | `endpreis` | `anteil_pro_person` | `rest_euro` | Erwartete `print()`-Ausgabe |
| --- | --- | --- | --- | --- | --- | --- |
| Startwerte `(150, 6, 20, 4)` | – | – | – | – | – | – |
| `zwischensumme = ...` | `450` | – | – | – | – | – |
| `rabatt_betrag = ...` | `450` | `90.0` | – | – | – | – |
| `endpreis = ...` | `450` | `90.0` | `360.0` | – | – | – |
| `anteil_pro_person = ...` | `450` | `90.0` | `360.0` | `90.0` | – | – |
| `rest_euro = ...` | `450` | `90.0` | `360.0` | `90.0` | `0.0` | – |
| `print(...)`-Zeilen | `450` | `90.0` | `360.0` | `90.0` | `0.0` | `Zwischensumme: 450` / `Rabattbetrag: 90.0` / `Endpreis: 360.0` / `Anteil pro Person: 90.0` / `Restbetrag: 0.0` |

**Wichtige Datentyp-Regeln (Bewertungshinweis):**
1. `zwischensumme = 150 + 6 * 50 = 450` (`int`, Punkt vor Strich).
2. `rabatt_betrag = 450 * 20 / 100 = 90.0` (`float`, denn die Standarddivision `/` liefert in Python immer `float`).
3. `endpreis = 450 - 90.0 = 360.0` (`float`).
4. `anteil_pro_person = 360.0 // 4 = 90.0` (`float`, denn `//` mit einem `float`-Operanden liefert `float`).
5. `rest_euro = 360.0 % 4 = 0.0` (`float`, denn `%` mit einem `float`-Operanden liefert `float`).

---

## Aufgabe 2: Fehleranalyse und Code-Korrektur

**Fehlerhafter Code:**

```python
def berechne_gesamtbetrag(einzelbetraege):
    gesamtbetrag = 0
    for betrag in einzelbetraege:
        gesamtbetrag = gesamtbetrag * betrag
    return gesamtbetrag

positionen = [35.00, 95.50, 49.50]
ergebnis = berechne_gesamtbetrag(positionen)
print("Gesamtbetrag:", ergebnis)
```

### Musterlösung

- **a) Rückgabewert & Fehlerstelle:** Die Funktion gibt `0.0` (bzw. `0`) zurück. Der Fehler liegt in Zeile 4 innerhalb der `for`-Schleife: `gesamtbetrag = gesamtbetrag * betrag`.
- **b) Fehlerart & fachliche Begründung:** Es handelt sich um einen **logischen (semantischen) Fehler** – der Code ist syntaktisch gültig und läuft ohne Absturz durch, berechnet aber ein falsches Ergebnis. Für eine Summe muss addiert (`+`) werden (neutrales Element `0`). Durch die Multiplikation (`*`) mit dem Startwert `0` bleibt das Ergebnis in jedem Durchlauf `0.0` (`0 * 35.00 = 0.0`, `0.0 * 95.50 = 0.0` usw.).
- **c) Korrigierte Funktion:**

```python
def berechne_gesamtbetrag(einzelbetraege):
    gesamtbetrag = 0
    for betrag in einzelbetraege:
        gesamtbetrag += betrag  # Korrektur: Addition (+) statt Multiplikation (*)
    return gesamtbetrag
```

*(Mit `positionen = [35.00, 95.50, 49.50]` ergibt das korrekt `180.0`.)*
