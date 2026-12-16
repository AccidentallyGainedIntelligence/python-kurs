"""
Kapitel 05 – Praxisaufgabe: Caesar-Verschlüsselung und -Entschlüsselung.

Aufgabe:
Einen Text und eine ganzzahlige Verschiebung (z. B. 4: A -> E) einlesen
und den Text je nach gewähltem Modus verschlüsseln oder entschlüsseln.
"""

# Praxisbeispiel: Grundprinzip der symmetrischen Verschlüsselung (derselbe Schlüssel – hier der Verschiebewert –
# verschlüsselt und entschlüsselt den Text). Für echte Datensicherheit nutzt man heute moderne Verfahren wie AES
# oder TLS (bei HTTPS); das Prinzip der zyklischen Verschiebung mit Modulo (% 26) kommt aber z. B. bei ROT13
# (Spoiler-Texte in Foren verbergen) sowie bei zyklischen Berechnungen wie Wochentagen oder Uhrzeiten zum Einsatz.

# Eingaben einlesen:
# 1. Der zu bearbeitende Text.
text = input("Text eingeben: ")
# 2. Der Verschiebewert wird mit int(...) von Text in eine ganze Zahl umgewandelt.
verschiebung = int(input("Verschiebewert (z. B. 4): "))
# 3. .strip() entfernt versehentliche Leerzeichen am Rand, .lower() macht Großbuchstaben klein ("E" -> "e").
modus = input("Verschlüsseln (v) oder Entschlüsseln (e)? ").strip().lower()

# Beim Entschlüsseln wird in die entgegengesetzte Richtung verschoben: aus +3 wird -3.
if modus == "e":
    verschiebung = -verschiebung

# --- Lösung 1: Berechnung über Zeichencodes mit ord() und chr() ---
# ord(zeichen) liefert die eindeutige Zahl (Unicode-/ASCII-Code) eines Zeichens (z. B. ord("A") = 65).
# chr(zahl) wandelt diese Zahl wieder zurück in das passende Zeichen (z. B. chr(68) = "D").
ergebnis = ""
for zeichen in text:
    # Prüfen, ob das Zeichen ein Großbuchstabe zwischen A und Z ist:
    if "A" <= zeichen <= "Z":
        # Schritt 1: ord(zeichen) - ord("A") berechnet die Position im Alphabet von 0 (A) bis 25 (Z).
        # Schritt 2: + verschiebung verschiebt diese Position nach rechts (oder links bei negativem Wert).
        # Schritt 3: % 26 (Modulo / Rest der Division durch 26) sorgt dafür, dass nach Z (25) wieder bei A (0) weitergezählt wird.
        # Schritt 4: + ord("A") rechnet die Alphabet-Position wieder zurück auf den echten Zeichencode.
        neu = (ord(zeichen) - ord("A") + verschiebung) % 26 + ord("A")
        ergebnis += chr(neu)
    # Gleiche Berechnung für Kleinbuchstaben zwischen a und z (Startcode ist hier ord("a") = 97):
    elif "a" <= zeichen <= "z":
        neu = (ord(zeichen) - ord("a") + verschiebung) % 26 + ord("a")
        ergebnis += chr(neu)
    else:
        # Leerzeichen, Zahlen und Satzzeichen werden nicht verschoben, sondern unverändert angehängt.
        ergebnis += zeichen

print("Ergebnis:", ergebnis)

# --- Lösung 2 (Alternative): Alphabet-Strings + .index() statt ord()/chr() ---
# Vorteil dieser Variante: Man braucht keine Zeichencodes (ord/chr), sondern sucht die Position direkt
# in einem selbst geschriebenen Alphabet-String (Index 0 = 'a'/'A' bis Index 25 = 'z'/'Z').
kleinbuchstaben = "abcdefghijklmnopqrstuvwxyz"
grossbuchstaben = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ergebnis_alt = ""

for zeichen in text:
    if zeichen in kleinbuchstaben:
        # .index(zeichen) liefert die aktuelle Position des Buchstabens im Alphabet-String (0 bis 25).
        index = kleinbuchstaben.index(zeichen)
        # Verschieben und mit % 26 am Ende des Alphabets wieder vorne (bei Index 0) beginnen.
        neuer_index = (index + verschiebung) % 26
        # Den Buchstaben an der neuen Position aus dem String lesen und an das Ergebnis anhängen.
        ergebnis_alt += kleinbuchstaben[neuer_index]
    elif zeichen in grossbuchstaben:
        # Identischer Ablauf für Großbuchstaben.
        index = grossbuchstaben.index(zeichen)
        neuer_index = (index + verschiebung) % 26
        ergebnis_alt += grossbuchstaben[neuer_index]
    else:
        ergebnis_alt += zeichen  # Sonderzeichen und Leerzeichen bleiben

print("Ergebnis (Alternative):", ergebnis_alt)
