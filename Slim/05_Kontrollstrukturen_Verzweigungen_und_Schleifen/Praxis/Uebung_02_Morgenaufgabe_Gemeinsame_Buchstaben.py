"""Kapitel 05 – Übung: Gemeinsame Buchstaben mehrerer Wörter ermitteln. (Slim)."""


words = ["karton", "traktor", "reaktor"]

common_letters = sorted(set.intersection(*map(set, words)))

print("\n".join(common_letters))

gemeinsam = set(words[0])

for wort in words[1:]:
    gemeinsam = gemeinsam.intersection(set(wort))

print("\nSchrittweise geprüft:", sorted(gemeinsam))
