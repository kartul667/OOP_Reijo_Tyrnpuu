#Reijo Türnpuu
#IT-24 Rühm 2
#12.11.2025
#Pärilikkus - Ülesanded

#1. Sõidukid ja bussid:
class Soiduk:
    def __init__(self, maxKiirus, nimi, kohad):
        self.maxKiirus = maxKiirus
        self.nimi = nimi
        self.kohad = kohad
    
class Buss(Soiduk):
    def __init__(self, hind, soitjad):
        super().__init__(maxKiirus, nimi, kohad)
        self.hind = hind
        self.soitjad = soitjad
        
    def ostaPilet(shind, soitjad):
        if soitjad <= 0:
            print("Palun ostke pilet tolvan.")
        else:
            skokku = 0
            kokku = 0
            kokku = shind * soitjad
            skokku += soitjad
            return f"hind kokku on " + str(kokku) + " eurot ja sõitjaid on kokku " + str(skokku)

ostjad = Buss.ostaPilet(9, 5)
print(ostjad)