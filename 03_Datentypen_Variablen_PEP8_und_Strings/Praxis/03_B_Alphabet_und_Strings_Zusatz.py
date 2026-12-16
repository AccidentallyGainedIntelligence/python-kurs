"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 03 · PRAXIS 3
  Zeichenketten in der Praxis: Indizes, Initialen, Vokale und Wiederholung
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Mit [0] und [-1] gezielt auf Anfang und Ende einer Zeichenkette zugreifen.
  2. Mit .upper(), .replace() und f-Strings typische Textaufgaben wie
     URL-Slugs, Initialen-Avatare und Zeichenfilter umsetzen.
  3. Eine Zeichenkette mit dem Wiederholungsoperator (*) vervielfachen.

Stell dir vor, wir bauen kleine Texthelfer für eine Web-App: aus einem
Kontaktnamen entstehen die Initialen "L.B.", aus einem Titel eine saubere
Web-Adresse mit Bindestrichen und aus einem Stern eine 8er-Leiste:

  "Lukas" [0] ──► "L"  ┐
                       ├──►  f"{vorname[0].upper()}.{nachname[0].upper()}."  ──►  "L.B."
  "Berger"[0] ──► "B"  ┘

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  Index [0]  │ Greift auf das allererste Zeichen einer Zeichenkette zu; [-1]
  und [-1]   │ greift immer direkt auf das allerletzte Zeichen zu.

  .upper()   │ String-Methode, die alle Buchstaben in Großbuchstaben wandelt
             │ und das Ergebnis als neuen String zurückgibt.

  .replace() │ Ersetzt jedes Vorkommen einer Teilzeichenkette durch eine neue
             │ (z. B. Leerzeichen durch Bindestriche).

  for-Schleife│ Kontrollstruktur, die eine Zeichenkette Zeichen für Zeichen
             │ durchläuft — hier alle Vokale nacheinander.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR HOLEN DEN ERSTEN UND LETZTEN BUCHSTABEN DES ALPHABETS
# ──────────────────────────────────────────────────────────────────────────────
#  Mit [0] lesen wir "a", mit [-1] lesen wir "z" — und hängen jeweils direkt
#  .upper() an, um die Großbuchstaben "A" und "Z" zu erhalten.

alphabet = "abcdefghijklmnopqrstuvwxyz"
print("Erster Buchstabe groß:", alphabet[0].upper())
print("Letzter Buchstabe groß:", alphabet[-1].upper())


# ──────────────────────────────────────────────────────────────────────────────
#  2 · WIR VERKETTEN TEXTE UND ERSETZEN LEERZEICHEN DURCH BINDESTRICHE
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst wandeln wir "Python lernen" komplett in Großbuchstaben um und hängen
#  mit + drei Ausrufezeichen an. Danach bauen wir aus einem Satz mit .replace()
#  eine kompakte Bindestrich-Schreibweise.

beispiel = "Python lernen"
print("\nGroß + !!!:", beispiel.upper() + "!!!")

satz = "Ein kurzer Satz mit Leerzeichen"
print("Mit Bindestrichen:", satz.replace(" ", "-"))


# ──────────────────────────────────────────────────────────────────────────────
#  3 · WIR ERZEUGEN INITIALEN AUS VOR- UND NACHNAME
# ──────────────────────────────────────────────────────────────────────────────
#  Genau so entstehen die runden Initialen-Kreise in Kontakt-Apps: Jeweils
#  Index [0] holen, großschreiben und per f-String mit Punkten verbinden.

vorname = "Lukas"
nachname = "Berger"
initialen = f"{vorname[0].upper()}.{nachname[0].upper()}."
print("Initialen:", initialen)


# ──────────────────────────────────────────────────────────────────────────────
#  4 · WIR ERSETZEN ALLE VOKALE UND WIEDERHOLEN EIN SYMBOL
# ──────────────────────────────────────────────────────────────────────────────
#  Wir starten mit einer Kopie "ersetzt = satz_vokale", damit das Original
#  unverändert bleibt. In der for-Schleife tauschen wir jeden Vokal (klein und
#  groß inkl. Umlaute) gegen "*" aus. Zum Schluss wiederholen wir "★" 8-mal.

satz_vokale = "Morgen startet ein neues Projekt"
ersetzt = satz_vokale
for vokal in "aeiouäöüAEIOUÄÖÜ":
    ersetzt = ersetzt.replace(vokal, "*")
print("Ohne Vokale:", ersetzt)

symbol = "★"
print("Symbol 8x:", symbol * 8)


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Methodenverkettung (Method Chaining):
#     Auf das Ergebnis eines Indexzugriffs wie alphabet[0] (ebenfalls ein str)
#     kann unmittelbar eine String-Methode wie .upper() angewendet werden.
#
#  2. Schrittweise Ersetzung in einer Schleife:
#     Da Strings unveränderlich (immutable) sind, muss der Rückgabewert von
#     ersetzt.replace(...) in jedem Schleifendurchlauf erneut an ersetzt
#     zugewiesen werden.
#
#  3. String-Vervielfachung:
#     Der Operator * wiederholt eine Zeichenkette n-mal (str * int) und eignet
#     sich für Trennlinien, Fortschrittsbalken oder Symbolleisten.
#
# ══════════════════════════════════════════════════════════════════════════════
