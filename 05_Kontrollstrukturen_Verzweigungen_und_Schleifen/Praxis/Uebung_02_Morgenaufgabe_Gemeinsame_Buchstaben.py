"""
Kapitel 05 – Übung: Gemeinsame Buchstaben mehrerer Wörter ermitteln.

Aufgabe:
Alle Buchstaben finden und alphabetisch sortiert ausgeben, die in jedem
einzelnen Wort einer vorgegebenen Wortliste vorkommen.

Beispiel:
words = ['karton', 'traktor', 'reaktor']
Erwartete Ausgabe:
a
k
o
r
t
"""

# Praxisbeispiel: Gemeinsame Schnittmenge in echten Apps finden – z. B. in einer Kalender-App die Zeitslots ermitteln,
# an denen alle Teammitglieder gleichzeitig frei sind, oder in einem Online-Shop Produkte filtern, die alle gewählten
# Kriterien gleichzeitig erfüllen.

# Liste mit drei Wörtern (Strings), deren gemeinsame Buchstaben gefunden werden sollen.
words = ["karton", "traktor", "reaktor"]

# --- Lösung 1: Kompakte Form mit Set-Schnittmenge (intersection) ---
# 1. map(set, words) wandelt jedes Wort in ein Set (Menge ohne doppelte Buchstaben) um:
#    {'k', 'a', 'r', 't', 'o', 'n'}, {'t', 'r', 'a', 'k', 'o'}, {'r', 'e', 'a', 'k', 't', 'o'}.
# 2. Der Stern * entpackt diese einzelnen Sets als separate Argumente für set.intersection(...).
# 3. set.intersection(...) behält nur die Buchstaben, die in allen übergebenen Sets vorkommen.
# 4. sorted(...) sortiert das Ergebnis alphabetisch und gibt eine Liste zurück: ['a', 'k', 'o', 'r', 't'].
common_letters = sorted(set.intersection(*map(set, words)))

# "\n".join(...) verbindet die Elemente der Liste mit einem Zeilenumbruch (\n),
# sodass jeder Buchstabe in einer eigenen Zeile ausgegeben wird.
print("\n".join(common_letters))

# --- Lösung 2: Schritt-für-Schritt-Variante zum besseren Verständnis ---
# Mit den Buchstaben des ersten Wortes (words[0]) als Start-Menge beginnen.
gemeinsam = set(words[0])

# Mit Slicing words[1:] alle übrigen Wörter ab Index 1 durchlaufen (das erste Wort wird übersprungen).
for wort in words[1:]:
    # Bei jedem Wort nur die Buchstaben behalten, die sowohl in 'gemeinsam' als auch im aktuellen 'wort' vorkommen.
    gemeinsam = gemeinsam.intersection(set(wort))

# Das Endergebnis alphabetisch sortiert ausgeben (\n sorgt am Anfang für eine Leerzeile).
print("\nSchrittweise geprüft:", sorted(gemeinsam))
