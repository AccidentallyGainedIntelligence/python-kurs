"""Kapitel 04 · Übung 4: Listenelemente mit .append() anfügen und mit .pop(0) entnehmen."""

# Startliste mit zwei Städten
staedte = ["Hamburg", "Köln"]
print("Startliste:", staedte)

# Hinten anfügen (.append) und erstes Element entnehmen (.pop(0))
staedte.append("Leipzig")
entfernt = staedte.pop(0)

print("Entfernte Stadt:", entfernt)
print("Veränderte Liste:", staedte)
