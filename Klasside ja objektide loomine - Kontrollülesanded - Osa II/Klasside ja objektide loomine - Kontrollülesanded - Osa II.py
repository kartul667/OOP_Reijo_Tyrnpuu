#Reijo Türnpuu
#IT-24 Rühm 2
#11.11.2025
#Klasside ja objektide loomine - Kontrollülesanded - Osa II

#1. Pangakonto
class Pangakonto:
    def __init__(self, kontoseis, nimi):
        self.kontoseis = kontoseis
        self.nimi = nimi
    def raha(r1):
        return raha
    def rahaLisamine(self, raha):
        if raha > 0:
            self.kontoseis += raha
        else:
            print("Vaene oled, peame hakkama sulle annetama.")
    def rahaValjavotmine(self, raha):
        if raha <= 0:
            print("Palun võtke rohkem raha.")
        elif (self.kontoseis - raha) <= 0:
            print("Pole piisavalt raha kontol.")
        else:
            self.kontoseis -= raha

Reijo = Pangakonto(420, "Reijo")
#Reijo.rahaLisamine(5)
Reijo.rahaValjavotmine(0)
print(Reijo.kontoseis)

Andiana = Pangakonto(50, "Andiana")
Andiana.rahaLisamine(0)
#Andiana.rahaValjavotmine(100)
print(Andiana.kontoseis)

#2. Päeviku sissekanne
class Sissekanne:
    kp = "11.11.2025"
    def __init__(self, tyyp, varv, tundideArv, hinne=0):
        self.tyyp = tyyp
        self.varv = varv
        self.tundideArv = tundideArv
        self.hinne = hinne
    def muudaHinnet(self, hinne):
        if self.hinne < 0:
            print("Kuidas sa nii halb oled, et hinne on negatiivne?")
        elif self.hinne == 2:
            self.hinne += 1
            return self.hinne
        elif self.hinne > 5:
            self.hinne = 5
            return self.hinne
        elif self.hinne < 2 and self.hinne >= 0:
            self.hinne += 3
            return self.hinne
        else:
            return self.hinne
    def muudaTyyp(self, tyyp, varv):
        if self.tyyp == "Praktiline":
            self.varv = "roheline"
            return self.varv
        elif self.tyyp == "Teooria":
            self.varv = "valge"
            return self.varv
        elif self.tyyp == "Iseseisev":
            self.varv = "kollane"
            return self.varv
        else:
            print("Sellist tüüpi pole.")
    def tundideArv(self, tundideArv):
        if self.tundideArv >= 1 and self.tundideArv <= 10:
            print("Tundide arv sobib")
        elif self.tundideArv <= 0 or self.tundideArv > 11:
            print("Tundide arv ei sobi")
test = Sissekanne("Teooria", "punane",8, 2)
print(test.muudaHinnet(2))
print(test.muudaTyyp("Praktiline", "punane"))
print(test.tundideArv)