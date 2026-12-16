from abc import ABC, abstractmethod

# ABC - abstract base class
# definiert einen Vertrag für alle konkreten Zahlungsarten
# von dieser Klasse können keine Objekte erzeugt werden
class Zahlungsart(ABC):
    # Abstrakte Methode: konkrete Unterklassen müssen diese Methode implementieren
    # Wie genau sie die Zahlung durchführen bleibt ihnen überlassen
    @abstractmethod
    def bezahlen(self, betrag):
        pass

# Konkrete Klasse, die den Vertrag von Zahlungsart erfüllt
# Realisierung einer Schnittstelle
class PayPalZahlung(Zahlungsart):
    def bezahlen(self, betrag):
        print(f"{betrag} Euro per PayPal bezahlt.")

# eine weitere konkrete Klasse, die den Vertrag ebenfalls (aber anders) erfüllt
class Kreditkartenzahlung(Zahlungsart):
    def bezahlen(self, betrag):
        print(f"{betrag} Euro per Kreditkarte bezahlt.")

# Zwei Zahlungsarten erstellen
paypal = PayPalZahlung()
kreditkarte = Kreditkartenzahlung()

# jede Zahlungsart implementiert ihre eigene bezahlen()-Methode, 
# die jeweils den Schnittstellenvertrag erfüllt 
# und deswegen genau gleich verwendet werden können
paypal.bezahlen(50)
kreditkarte.bezahlen(100)


# Zusatz: Programmieren gegen eine Schnittstelle
# Die Funktion muss nicht wissen, welche konkrete Zahlungsart verwendet wird. 
# Sie kennt lediglich den Vertrag der abstrakten Basisklasse.
# Eine Funktion, die mit beliebigen Zahlungsarten funktioniert
def zahlung_ausfuehren(zahlungsart, betrag):
    zahlungsart.bezahlen(betrag)


zahlung_ausfuehren(paypal, 25.0)
zahlung_ausfuehren(kreditkarte, 75.0)