"""
Kapitel 05 – Vertiefung: Alle Primzahlen bis zu einer gewählten Obergrenze finden.

Aufgabe:
Eine ganze Zahl als Obergrenze einlesen, alle Zahlen ab 2 bis zu diesem
Grenzwert prüfen und sämtliche Primzahlen ausgeben.
(Primzahlen sind ganze Zahlen >= 2, die nur durch 1 und sich selbst teilbar sind.)
"""

# Praxisbeispiel: Primzahlen sind die Grundlage moderner Verschlüsselungsverfahren wie RSA (für HTTPS-Zertifikate,
# SSH-Schlüssel und digitale Signaturen), weil sich zwei sehr große Primzahlen schnell multiplizieren lassen,
# die umgekehrte Zerlegung in Primfaktoren aber extrem viel Rechenzeit erfordert.
# Gleichzeitig zeigt der Vergleich von Lösung 1 (bis zur Quadratwurzel + break) und Lösung 2 (alle Teiler),
# wie gezielte Laufzeitoptimierung Programme bei großen Eingaben deutlich schneller macht.

# Obergrenze als ganze Zahl einlesen (z. B. 20).
grenze = int(input("Bis zu welcher Zahl sollen Primzahlen gesucht werden? "))

# --- Lösung 1: Optimierte Prüfung bis zur Quadratwurzel + Sammeln in einer Liste ---
primzahlen = []

# Primzahlen beginnen erst bei 2 (0 und 1 sind keine Primzahlen).
# range(2, grenze + 1) läuft von 2 bis einschließlich grenze.
for zahl in range(2, grenze + 1):
    # Flag-Variable: Wir nehmen zuerst an, dass 'zahl' eine Primzahl ist.
    ist_prim = True

    # Optimierung: Man muss Teiler nur bis zur Quadratwurzel (zahl ** 0.5) prüfen.
    # Grund: Hat eine Zahl einen Teiler größer als ihre Wurzel, gibt es immer auch einen Partner-Teiler
    # kleiner oder gleich der Wurzel (z. B. bei 36 = 4 * 9 findet man schon 4 <= 6).
    # int(...) schneidet Nachkommastellen ab, + 1 schließt die Wurzel selbst mit ein.
    for teiler in range(2, int(zahl ** 0.5) + 1):
        # % (Modulo) liefert den Divisionsrest. Ist der Rest 0, geht die Division ohne Rest auf -> kein Primzahl-Kandidat.
        if zahl % teiler == 0:
            ist_prim = False
            # Sobald ein einziger Teiler gefunden ist, müssen keine weiteren Teiler geprüft werden -> break spart Rechenzeit.
            break

    # Wenn kein Teiler gefunden wurde (ist_prim blieb True), die Zahl an die Ergebnisliste anhängen.
    if ist_prim:
        primzahlen.append(zahl)

print(f"Primzahlen bis {grenze}:", primzahlen)

# --- Lösung 2 (Alternative): Alle Teiler bis zahl - 1 prüfen ---
# Unterschied zu Lösung 1:
# - Die innere Schleife prüft einfach alle möglichen Teiler von 2 bis zahl - 1 (ohne Wurzel-Optimierung und ohne break).
# - Das ist kürzer zu merken, braucht bei großen Zahlen aber deutlich mehr Durchläufe.
# - Gefundene Primzahlen werden sofort Zeile für Zeile ausgegeben statt in einer Liste gesammelt.
print(f"\nAlternative – Primzahlen bis {grenze}:")
for zahl in range(2, grenze + 1):
    ist_prim = True
    # range(2, int(zahl)) erzeugt alle ganzen Zahlen von 2 bis zahl - 1.
    for i in range(2, int(zahl)):
        if zahl % i == 0:
            ist_prim = False
    if ist_prim:
        print(zahl)
