"""Kapitel 13 – Zusatzaufgaben 1 bis 3: Spalten-Slicing, Ersetzen & Differenz.

Aufgabenstellungen:
1. Extrahieren Sie aus einer 3x3-Matrix ausschliesslich die dritte Spalte aller
   Zeilen per 2D-Slicing.
2. Entfernen Sie die zweite Spalte einer 3x3-Matrix und fuegen Sie an derselben
   Position eine neue Spalte mit Ersatzwerten ein.
3. Berechnen Sie die Mengendifferenz zweier 1D-Arrays, sodass alle Werte aus
   Array ``a`` entfernt werden, die auch in Array ``b`` vorkommen.

>>> extrahiere_dritte_spalte(np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])).tolist()
[30, 60, 90]
>>> ersetze_zweite_spalte(np.array([[15, 28, 61], [74, 19, 33], [42, 85, 57]]), np.array([[99, 99, 99]])).tolist()
[[15, 99, 61], [74, 99, 33], [42, 99, 57]]
>>> entferne_elemente(np.array([10, 20, 30, 40, 50, 60]), np.array([30, 40, 50, 70, 80, 90])).tolist()
[10, 20, 60]
"""

# NumPy-Modul unter dem Standard-Alias `np` importieren.
import numpy as np


# -----------------------------------------------------------------------------
# Zusatzaufgabe 1: Eine einzelne Spalte aus einem 2D-Array extrahieren
# -----------------------------------------------------------------------------
# Fachbegriffe:
# - Uebergabeparameter: `arr` (2D-`ndarray`, also `ndim == 2`, z. B. `shape == (3, 3)`).
# - Rueckgabewert: ein 1D-`ndarray` (`ndim == 1`, `shape == (3,)`) mit den Werten
#   der ausgewaehlten Spalte.
#
# Praxisbezug:
# Bei tabellarischen Daten (z. B. einer CSV-Tabelle mit den Spalten
# Artikelnummer, Menge, Gesamtpreis) braucht man fuer eine Auswertung oft nur
# eine einzelne Spalte — etwa alle Gesamtpreise aller Zeilen.
def extrahiere_dritte_spalte(arr: np.ndarray) -> np.ndarray:
    """Extrahiert per 2D-Slicing ``[:, 2]`` aus jeder Zeile die dritte Spalte (Index 2)."""
    # 2D-Slicing in NumPy trennt die Achsen durch ein Komma: `arr[zeilen, spalten]`
    # - `:` vor dem Komma (`axis=0`): alle Zeilen von Anfang bis Ende.
    # - `2` nach dem Komma (`axis=1`): die dritte Spalte, weil Python und NumPy
    #   nullbasiert zaehlen (Index 0 = 1. Spalte, Index 1 = 2. Spalte, Index 2 = 3. Spalte).
    return arr[:, 2]


# -----------------------------------------------------------------------------
# Zusatzaufgabe 2: Eine Spalte gezielt loeschen und durch neue Werte ersetzen
# -----------------------------------------------------------------------------
# Fachbegriffe:
# - Uebergabeparameter: `sample_array` (Ausgangsmatrix) und `new_column`
#   (neue Spaltenwerte als `np.ndarray`).
# - Rueckgabewert: ein neues `np.ndarray` mit gleicher Form (`shape`), aber
#   ausgetauschter zweiter Spalte. Das Original-Array bleibt dabei unveraendert.
# - Achsen-Konzept (`axis`):
#   - `axis=0` arbeitet senkrecht ueber die Zeilen (z. B. eine ganze Zeile loeschen).
#   - `axis=1` arbeitet waagerecht ueber die Spalten (z. B. eine ganze Spalte loeschen).
#
# Praxisbezug:
# In der Datenbereinigung (Data Cleaning) muessen veraltete oder fehlerhafte
# Spalten in einer Tabelle — etwa eine falsch berechnete Rabattspalte — sauber
# entfernt und durch korrigierte Werte ersetzt werden.
def ersetze_zweite_spalte(sample_array: np.ndarray, new_column: np.ndarray) -> np.ndarray:
    """Loescht Spalte Index 1 mit ``np.delete`` und fuegt ``new_column`` mit ``np.insert`` ein."""
    # Schritt 1: `np.delete(sample_array, 1, axis=1)`
    # - `1`: Index der zweiten Spalte (nullbasierte Zaehlung).
    # - `axis=1`: Loeschrichtung sind die Spalten (nicht die Zeilen).
    # Ergebnis: eine neue 3x2-Matrix ohne die urspruengliche zweite Spalte.
    ohne_zweite = np.delete(sample_array, 1, axis=1)

    # Schritt 2: `np.insert(ohne_zweite, 1, new_column, axis=1)`
    # - `1`: Position, an der die neue Spalte wieder eingefuegt wird.
    # - `new_column`: die neuen Werte `[[99, 99, 99]]`.
    # - `axis=1`: Einfuegerichtung als Spalte, sodass wieder eine 3x3-Matrix entsteht.
    return np.insert(ohne_zweite, 1, new_column, axis=1)


# -----------------------------------------------------------------------------
# Zusatzaufgabe 3: Mengendifferenz (Elemente aus a entfernen, die in b stehen)
# -----------------------------------------------------------------------------
# Fachbegriffe:
# - Uebergabeparameter: zwei eindimensionale Arrays `a` und `b` (`np.ndarray`).
# - Rueckgabewert: neues 1D-`ndarray` mit allen eindeutigen Werten aus `a`,
#   die NICHT in `b` enthalten sind (mathematisch: `a \ b`), aufsteigend sortiert.
#
# Praxisbezug:
# Beim Abgleich von Kunden- oder Bestelllisten entfernt man haeufig bereits
# bearbeitete, stornierte oder abgemeldete Eintraege (`b`) aus einer Gesamtliste
# (`a`), um nur die wirklich offenen Datensaetze weiterzuverarbeiten.
def entferne_elemente(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Liefert die Mengendifferenz ``a \\ b`` mithilfe von ``np.setdiff1d``."""
    # `np.setdiff1d(a, b)` berechnet die Mengendifferenz in kompiliertem C-Code
    # ohne manuelle Python-Schleife und entfernt dabei gleichzeitig Duplikate.
    return np.setdiff1d(a, b)


# -----------------------------------------------------------------------------
# Hauptprogramm: Alle drei Zusatzaufgaben mit den Beispieldaten demonstrieren
# -----------------------------------------------------------------------------
if __name__ == "__main__":
    bsp1 = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])
    print("Zusatz 1 (3. Spalte):", extrahiere_dritte_spalte(bsp1))

    sample_array = np.array([[15, 28, 61], [74, 19, 33], [42, 85, 57]])
    new_column = np.array([[99, 99, 99]])
    print("Zusatz 2 (2. Spalte ersetzt):\n", ersetze_zweite_spalte(sample_array, new_column))

    a = np.array([10, 20, 30, 40, 50, 60])
    b = np.array([30, 40, 50, 70, 80, 90])
    print("Zusatz 3 (a ohne b):", entferne_elemente(a, b))
