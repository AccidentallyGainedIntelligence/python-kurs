"""
Kapitel 02 – Praxisaufgabe: Das „Zen of Python“ (import this) auf Deutsch.

Aufgabe:
Das eingebaute Modul `this` importieren, um die Design-Leitsätze von Python
anzuzeigen, und eine sinngemäße deutsche Übertragung darunter ausgeben.
"""

# Mit "import" lädt man in Python ein fertiges Modul (eine Sammlung von Code).
# Praxisbeispiel: In realen Projekten bindet man per import fertige Module ein – etwa "datetime"
# für Zeitstempel, "json" für Web-Schnittstellen (APIs) oder "csv" für Tabellenexporte.
# Das Modul "this" ist in Python eingebaut und gibt beim Laden sofort die 19 Leitsätze auf Englisch aus.
import this

# \n innerhalb einer Zeichenkette (str) erzeugt einen Zeilenumbruch, also hier eine Leerzeile davor.
print("\n--- Deutsche Übersetzung (sinngemäß) ---")

# Drei doppelte Anführungszeichen (""" ... """) leiten eine mehrzeilige Zeichenkette (str) ein.
# Praxisbeispiel: Mehrzeilige Zeichenketten mit """ ... """ nutzt man für E-Mail-Vorlagen,
# Hilfetexte im Terminal oder mehrzeilige SQL-Datenbankabfragen.
# Alle Zeilenumbrüche innerhalb dieses Blocks werden von print() unverändert mitausgegeben.
print("""
Schön ist besser als hässlich.
Explizit ist besser als implizit.
Einfach ist besser als komplex.
Komplex ist besser als verschachtelt.
Flach ist besser als tief.
Lesbarkeit zählt.
Spezialfälle sind nicht besonders genug, um die Regeln zu brechen.
Obwohl Praxistauglichkeit Reinheit schlägt.
Fehler sollten niemals stillschweigend übergangen werden –
es sei denn, sie werden ausdrücklich abgefangen.
Bei Unklarheit: widerstehe der Versuchung zu raten.
Es sollte einen – und möglichst nur einen – offensichtlichen Weg geben.
Jetzt ist besser als nie (obwohl nie oft besser ist als sofort).
Wenn die Lösung schwer zu erklären ist, ist sie eine schlechte Idee.
Wenn sie leicht zu erklären ist, könnte sie eine gute Idee sein.
Namensräume sind eine großartige Idee – lasst uns mehr davon nutzen!
""")
