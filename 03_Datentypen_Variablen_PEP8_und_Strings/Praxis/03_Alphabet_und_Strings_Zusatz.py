"""
Kapitel 03 – Praxisaufgabe: Zeichenketten, Indizes und String-Methoden.

Zeigt Index-Zugriff (erster und letzter Buchstabe), .upper(), .replace(),
das Extrahieren von Initialen, das Ersetzen von Vokalen und Zeichenwiederholung.
"""

# Teil 1: Erster (Index 0) und letzter Buchstabe (Index -1) in Großbuchstaben
# Praxisbeispiel: Indexzugriffe wie [0] und [-1] nutzt man beim Auslesen von Anfangsbuchstaben
# in Kontaktlisten, Länderkürzeln oder Dateinamen-Endungen.
# Eine Zeichenkette (str) besteht aus einzelnen Zeichen, die von links beginnend bei 0 nummeriert sind (Index).
alphabet = "abcdefghijklmnopqrstuvwxyz"
# alphabet[0] greift auf das allererste Zeichen ("a") zu; .upper() wandelt es in "A" um.
print("Erster Buchstabe groß:", alphabet[0].upper())    # A
# Negative Indizes zählen von rechts rückwärts: alphabet[-1] ist immer das letzte Zeichen ("z").
print("Letzter Buchstabe groß:", alphabet[-1].upper())  # Z

# Teil 2: String in Großbuchstaben + drei Ausrufezeichen
beispiel = "Python lernen"
# .upper() wandelt alle Kleinbuchstaben in Großbuchstaben um.
# Der Operator + hängt zwei Zeichenketten (str) direkt aneinander (Verkettung).
print("\nGroß + !!!:", beispiel.upper() + "!!!")

# Teil 3: Alle Leerzeichen durch Bindestriche ersetzen
# Praxisbeispiel: Leerzeichen durch Bindestriche zu ersetzen erzeugt saubere Web-Adressen
# (URL-Slugs wie "ein-kurzer-satz") und problemlose Dateinamen auf Servern.
satz = "Ein kurzer Satz mit Leerzeichen"
# .replace(alt, neu) erzeugt eine neue Zeichenkette, in der jedes Vorkommen von " " durch "-" ersetzt wird.
print("Mit Bindestrichen:", satz.replace(" ", "-"))

# Teil 4: Initialen aus Vor- und Nachname als Großbuchstaben
# Praxisbeispiel: Genau diese Logik erzeugt die runden Initialen-Avatare (z. B. "L.B.") in
# Microsoft Teams, Outlook oder Kontakt-Apps, wenn kein Profilfoto hinterlegt ist.
vorname = "Lukas"
nachname = "Berger"
# Mit Index [0] wird jeweils der erste Buchstabe geholt und mit .upper() großgeschrieben.
# Der f-String setzt beide Buchstaben mit Punkten dazwischen zu "L.B." zusammen.
initialen = f"{vorname[0].upper()}.{nachname[0].upper()}."
print("Initialen:", initialen)

# Teil 5: Alle Vokale (a, e, i, o, u, ä, ö, ü) durch * ersetzen
# Praxisbeispiel: Zeichenweises Ersetzen mit .replace() nutzen Chat-Filter zum Maskieren von
# Begriffen sowie Import-Skripte beim Bereinigen von Sonderzeichen in CSV-Dateien.
satz_vokale = "Morgen startet ein neues Projekt"
# Kopie des Ausgangstextes anlegen, damit satz_vokale unverändert erhalten bleibt.
ersetzt = satz_vokale
# Die for-Schleife geht die Zeichenkette "aeiouäöüAEIOUÄÖÜ" Zeichen für Zeichen durch.
# In jedem Durchlauf enthält die Variable vokal genau einen der Vokale (klein oder groß).
for vokal in "aeiouäöüAEIOUÄÖÜ":
    # In ersetzt wird der aktuelle Vokal überall durch "*" ersetzt und das Ergebnis wieder in ersetzt gespeichert.
    ersetzt = ersetzt.replace(vokal, "*")
print("Ohne Vokale:", ersetzt)

# Teil 6: Symbol 8-mal hintereinander in einer Zeile ausgeben
# Praxisbeispiel: Text-Wiederholung mit * baut im Terminal Trennlinien ("-" * 40),
# Fortschrittsbalken ("#" * 10) oder Sternebewertungen ("★" * 5) auf.
symbol = "★"
# Der Operator * wiederholt eine Zeichenkette (str) so oft wie die angegebene Ganzzahl (int), hier 8-mal.
print("Symbol 8x:", symbol * 8)
