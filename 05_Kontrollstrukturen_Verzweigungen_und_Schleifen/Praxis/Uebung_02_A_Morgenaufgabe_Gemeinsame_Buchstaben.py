"""Kapitel 05 – Übung 2: Gemeinsame Buchstaben mehrerer Wörter ermitteln."""

words = ["karton", "traktor", "reaktor"]

# Lösung 1: Kompakte Set-Schnittmenge über alle Wörter + alphabetische Sortierung
common_letters = sorted(set.intersection(*map(set, words)))
print("\n".join(common_letters))

# Lösung 2: Schrittweise Schnittmenge mit klassischer for-Schleife
gemeinsam = set(words[0])
for wort in words[1:]:
    gemeinsam = gemeinsam.intersection(set(wort))

print("\nSchrittweise geprüft:", sorted(gemeinsam))
