"""Kapitel 04 – Übung: Listenelemente anfügen und entfernen. (Slim)."""


staedte = ["Hamburg", "Köln"]
print("Startliste:", staedte)

staedte.append("Leipzig")

entfernt = staedte.pop(0)

print("Entfernte Stadt:", entfernt)
print("Veränderte Liste:", staedte)
