"""
══════════════════════════════════════════════════════════════════════════════
  KAPITEL 05 · THEORIE 1
  Entscheidungen im Programm treffen mit if, elif und else
══════════════════════════════════════════════════════════════════════════════

ZIEL & AGENDA DIESER DATEI:
  1. Verstehen, wie Programme mit if, elif und else je nach Situation
     unterschiedliche Wege einschlagen.
  2. Mehrere Bedingungen mit den logischen Operatoren and, or und not
     kombinieren.
  3. Mit dem Operator in schnell prüfen, ob ein Wert in einer Liste vorkommt.

Stell dir vor, wir schreiben eine Einlasskontrolle oder eine Wetter-App.
Das Programm darf nicht jedes Mal dasselbe ausgeben, sondern muss zuerst
prüfen, welche Bedingung gerade zutrifft.

Genau so arbeitet eine Verzweigung — von oben nach unten:

  Bedingung 1 (if)   ──▶ wahr?  ──▶ Block 1 ausführen, Rest überspringen!
       │ falsch
       ▼
  Bedingung 2 (elif) ──▶ wahr?  ──▶ Block 2 ausführen, Rest überspringen!
       │ falsch
       ▼
  Auffangzweig (else) ──▶ wird ausgeführt, wenn nichts darüber passte.

──────────────────────────────────────────────────────────────────────────────
  GLOSSAR VORAB (kurz und verständlich, damit kein Begriff im Code fremd wirkt)
──────────────────────────────────────────────────────────────────────────────
  if         │ Englisches Schlüsselwort für "wenn": Startet eine Prüfung. Der
             │ eingerückte Block darunter läuft nur, wenn die Bedingung wahr ist.

  elif       │ Kurz für "else if" ("sonst wenn"): Prüft eine weitere Bedingung,
             │ aber nur dann, wenn alle Prüfungen darüber falsch waren.

  else       │ Englisches Schlüsselwort für "sonst": Der Auffangzweig ohne
             │ eigene Bedingung – greift, wenn kein vorheriger Zweig gepasst hat.

  Boolean    │ Ein Wahrheitswert, der genau zwei Zustände kennt: True (wahr)
             │ oder False (falsch). Jede Bedingung liefert so einen Wert.

  and / not  │ Logische Operatoren: "and" verlangt, dass beide Bedingungen wahr
             │ sind; "not" kehrt True in False um und umgekehrt.

  in         │ Zugehörigkeits-Operator: Prüft, ob ein bestimmter Wert als
             │ Element in einer Liste (oder einem Text) enthalten ist.

  f-String   │ Eine Zeichenkette mit vorangestelltem f (z. B. f"{rolle}"),
             │ in der Variablenwerte direkt in geschweiften Klammern landen.
"""

# ──────────────────────────────────────────────────────────────────────────────
#  1 · WIR STARTEN MIT EINER EINFACHEN WETTER-ENTSCHEIDUNG (if / elif / else)
# ──────────────────────────────────────────────────────────────────────────────
#  Zuerst legen wir eine Temperatur fest. Danach prüft Python die Zweige der
#  Reihe nach von oben nach unten. Sobald die erste passende Stufe gefunden ist,
#  führt Python genau diesen eingerückten Block aus und ignoriert den Rest:
#
#    temperatur = 18
#    ┌─────────────────────┬─────────────────────────────────────────┐
#    │ temperatur >= 25 ?  │ False (18 ist kleiner als 25)           │
#    │ temperatur >= 15 ?  │ True  -> "Angenehm – leichte Jacke..."  │
#    │ else                │ wird übersprungen                       │
#    └─────────────────────┴─────────────────────────────────────────┘

temperatur = 18

if temperatur >= 25:
    print("Es ist warm – T-Shirt reicht.")
elif temperatur >= 15:
    print("Angenehm – eine leichte Jacke ist gut.")
else:
    print("Es ist kühl – warm anziehen.")


# ──────────────────────────────────────────────────────────────────────────────
#  2 · JETZT VERKNÜPFEN WIR MEHRERE BEDINGUNGEN MIT and UND not
# ──────────────────────────────────────────────────────────────────────────────
#  Im Alltag reicht eine einzelne Bedingung oft nicht aus. Beim Einlass zu
#  einer Veranstaltung brauchen wir zum Beispiel das Mindestalter UND ein
#  gültiges Ticket. Mit "and" prüfen wir beides gleichzeitig; mit "not" fragen
#  wir gezielt ab, ob das Ticket fehlt.

alter = 20
hat_ticket = True

if alter >= 18 and hat_ticket:
    print("\nEintritt erlaubt.")
elif not hat_ticket:
    print("\nBitte zuerst ein Ticket kaufen.")
else:
    print("\nEintritt erst ab 18 Jahren.")


# ──────────────────────────────────────────────────────────────────────────────
#  3 · ZUM SCHLUSS PRÜFEN WIR ZUGANGSRECHTE MIT DEM OPERATOR in
# ──────────────────────────────────────────────────────────────────────────────
#  Statt viele Vergleiche mit "or" aneinanderzureihen, sammeln wir alle
#  erlaubten Rollen in einer Liste. Mit "rolle in erlaubte_rollen" fragt
#  Python in einer einzigen, gut lesbaren Zeile ab, ob die Rolle dabei ist.

erlaubte_rollen = ["Admin", "Dozent", "Support"]
rolle = "Dozent"

if rolle in erlaubte_rollen:
    print(f"Rolle '{rolle}' hat Zugriff.")
else:
    print(f"Rolle '{rolle}' hat keinen Zugriff.")


# ══════════════════════════════════════════════════════════════════════════════
#  MERKSÄTZE ZUM MITNEHMEN (PRÜFUNGSSICHERE FACHSPRACHE)
# ══════════════════════════════════════════════════════════════════════════════
#
#  1. Struktur einer Verzweigung (Selektion):
#     Nach if, elif und else steht zwingend ein Doppelpunkt (:). Der zugehörige
#     Anweisungsblock wird einheitlich um 4 Leerzeichen eingerückt.
#
#  2. Auswertungsreihenfolge:
#     In einer if/elif/else-Kette wird höchstens ein einziger Zweig ausgeführt –
#     nämlich der erste, dessen Bedingung den Wahrheitswert True liefert.
#
#  3. Logische Verknüpfungen und Zugehörigkeit:
#     Mit and, or und not lassen sich Bedingungen kombinieren; der Operator in
#     prüft die Zugehörigkeit eines Elements zu einer Sequenz oder Sammlung.
#
# ══════════════════════════════════════════════════════════════════════════════
