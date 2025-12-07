#Reijo Türnpuu
#IT-24 Rühm 2
#12.11.2025
#Pärilikkus - ülesanded II

#Imetajad ja inimesed
class Loomad:
    def __init__(self, jalad, korgus, toitumine, vanus):
        self.jalad = jalad
        self.korgus = korgus
        self.toitumine = toitumine
        self.vanus = vanus
        
    def kasva(korgus, arv):
        ukorgus = korgus + arv
        return ukorgus
    def vanane(vanus, arv):
        uvanus = vanus + arv
        return uvanus
    
class Imetajad(Loomad):
    def __init__(self, sugu):
        super().__init__(jalad, korgus, toitumine, vanus)
        self.sugu = sugu
        
    def sure(vanus):
        if vanus > 211:
            print("Imetaja surnud. Vanemaid imetajaid ei ole olnud")

class Inimesed(Imetajad):
    def __init__(self, nimi, kodakondsus):
        super().__init__(sugu)
        self.nimi = nimi
        self.kodakondsus = kodakondsus
        
    def sure(vanus):
        if vanus > 121:
            print("Inimene surnud. Vanemaid inimesi ei ole olnud")
    
    def valjastaAndmed(nimi, kodakondsus, vanus, korgus, sugu, toitumine):
        return f"Tere " + str(nimi) + ", sa oled pärit " + str(kodakondsus) + ". Sa oled " + str(vanus) + " aastat vana ning oled " + str(korgus) + " cm kõrge. Sa oled " + str(sugu) + " soost ja sa oled " + str(toitumine) + " toitlane."

Toomas = Inimesed.valjastaAndmed("Toomas", "Eestist", 69, 188, "M", "taime")
print(Toomas)