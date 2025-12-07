#Reijo Türnpuu
#IT-24 Rühm 2
#26.11.2025
#OOP - Klassid ja pärilikkus (HINDELINE)

#1. Õpilased ja õpetajad
class Inimene:
    def __init__(self, nimi, vanus):
        self.nimi = nimi
        self.vanus = vanus
    
    def Vanane(vanus, arv):
        vanus = vanus + arv
        return vanus

class Opilane(Inimene):
    def __init__(self, ryhm, keskmineHinne, energia, nimi, vanus):
        super().__init__(nimi, vanus)
        self.ryhm = ryhm
        self.keskmineHinne = keskmineHinne
        self.energia = energia
        
    def Opi(self):
        if self.energia < 30:
            if self.keskmineHinne < 2:
                self.keskmineHinne = 2
            return f"Õppida ei saa, sest energiat on liiga vähe."
        elif self.energia >= 30:
            if self.keskmineHinne > 5:
                return f"Õppida ei saa, sest keskmineHinne on liiga kõrge."
            elif self.keskmineHinne > 2 or self.keskmineHinne < 5:
                self.keskmineHinne += 0.1
                self.energia -= 5
                return f"Õpilane nimega " + self.nimi + " õppis, ta keskmine hinne on nüüd " + str(self.keskmineHinne) + " ja tal jäi järgi " + str(self.energia) + " energiat."
    
    def Puhka(self):
        tund = int(input("Sisestage tundide arv: "))
        puhkus = tund * 10
        self.energia += puhkus
        if self.energia > 100:
            self.energia = 100
        return f"Õpilane nimega " + self.nimi + " puhkas " + str(tund) + " tundi ja tal on nüüd " + str(self.energia) + " energiat."

class Opetaja(Inimene):
    def __init__(self, energia, nimi, vanus):
        super().__init__(nimi, vanus)
        self.energia = energia
        
    def Opeta(self):
        if self.energia < 20:
            return f"Enam ei saa õpetada, väsisite ära."
        elif self.energia > 20:
            self.energia -= 10
            return f"Õpetaja nimega " + self.nimi + " õpetas ja tal jäi järgi " + str(self.energia) + " energiat."
    
    def Puhka(self):
        tund = int(input("Sisestage tundide arv: "))
        puhkus = tund * 15
        self.energia += puhkus
        if self.energia > 100:
            self.energia = 100
        return f"Õpetaja nimega " + self.nimi + " puhkas " + str(tund) + " tundi ja tal on nüüd " + str(self.energia) + " energiat."
        
opilane1 = Opilane("IT-24", 3, 75, "Taniel", 18)
print(Opilane.Opi(opilane1))
print(Opilane.Puhka(opilane1))
print()
opilane2 = Opilane("IT-24 II", 4, 25, "Sander", 17)
print(Opilane.Opi(opilane2))
print(Opilane.Puhka(opilane2))
print()
opetaja1 = Opetaja(35, "Helen", 28)
print(Opetaja.Opeta(opetaja1))
print(Opetaja.Puhka(opetaja1))
print()
opetaja2 = Opetaja(10, "Meelis", 28)
print(Opetaja.Opeta(opetaja2))
print(Opetaja.Puhka(opetaja2))

#2. Kujundid
class Kujund:
    def __init__(self, nurkadeArv, pindala=0):
        self.nurkadeArv = nurkadeArv
        self.pindala = pindala
    
class Ring(Kujund):
    def __init__(self, raadius, nurkadeArv=0, pindala=0):
        super().__init__(nurkadeArv, pindala)
        self.raadius = raadius
    
    def arvutaPindala(self):
        pindala = self.raadius * self.raadius * 3.14
        return f"Ringi pindala on " + str(pindala) + " ühikut."

class Ristkylik(Kujund):
    def __init__(self, korgus, laius, nurkadeArv=4, pindala=0):
        super().__init__(nurkadeArv, pindala)
        self.korgus = korgus
        self.laius = laius
        
    def arvutaPindala(self):
        pindala = self.korgus * self.laius
        return f"Ristküliku pindala on " + str(pindala) + " ühikut."

ring1 = Ring(4)
print(Ring.arvutaPindala(ring1))
ring2 = Ring(1.5)
print(Ring.arvutaPindala(ring2))
ristkylik1 = Ristkylik(5, 10)
print(Ristkylik.arvutaPindala(ristkylik1))
ristkylik2 = Ristkylik(11, 7)
print(Ristkylik.arvutaPindala(ristkylik2))