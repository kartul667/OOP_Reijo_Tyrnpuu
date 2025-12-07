#Reijo Türnpuu
#IT-24 Rühm 2
#19.11.2025
#Pärilikkus - sport

class Treening:
    def __init__(self, ala, kestus, kulu=0):
        self.ala = ala
        self.kestus = kestus
        self.kulu = kulu

    def arvutaKulu(self):
        if self.ala == "jooks":
            self.kulu = self.kestus * 10
        elif self.ala == "ujumine":
            self.kulu = self.kestus * 13
        elif self.ala == "raskus":
            self.kulu = self.kestus * 8
        else:
            self.kulu = self.kestus * 5
        return self.kulu
    
class Sportlane(Treening):
    def __init__(self, nimi, ala, kestus, kulu=0, energia=50):
        super().__init__(ala, kestus, kulu)
        self.nimi = nimi
        self.energia = energia
        
    def treeni(self):
        if self.energia <= 20:
            return f"Pole piisavalt energiat treenimiseks"
        else:
            self.energia = self.energia - (self.kestus // 10)
            return f"Treening tehtud!" + " Treeningu kalorikulu on " + str(Treening.arvutaKulu(self)) + "."
    
    def puhka(self):
        minutid = self.kestus // 5
        if self.energia + minutid > 100:
            self.energia = 100
            return self.energia
        else:
            self.energia += minutid
            return self.energia
        
    def __str__(self):
        return f"Ala on " + str(self.ala) + ", kestus on " + str(self.kestus) + ", kalorikulu on " + str(self.kulu) + ", energiat on " + str(self.energia) + "."
        

sportlane1 = Sportlane("Tanel", "istumine", 67)
print(Sportlane.treeni(sportlane1))
print(Sportlane.puhka(sportlane1))
for i in range(11):
    sportlane1.treeni()
print(sportlane1)