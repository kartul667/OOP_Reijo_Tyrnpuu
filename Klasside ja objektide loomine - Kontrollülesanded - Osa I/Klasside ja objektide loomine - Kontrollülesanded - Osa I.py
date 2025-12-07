#Reijo Türnpuu
#IT-24 Rühm 2
#11.11.2025
#Klasside ja objektide loomine - Kontrollülesanded - Osa I

#1. Seade
class Seade:
    kmp = 22
    def __init__(self, tootekood, nimetus, hind, kmhind=0):
        self.tootekood = tootekood
        self.nimetus = nimetus
        self.hind = hind
        self.kmhind = kmhind
        
    def get_tootekood(self):
        return self.tootekood
    def set_tootekood(self, uus_tootekood):
        self.tootekood = uus_tootekood
        
    def get_nimetus(self):
        return self.nimetus
    def set_nimetus(self, uus_nimetus):
        self.nimetus = uus_nimetus
        
    def get_hind(self):
        return self.hind
    def set_hind(self, uus_hind):
        self.hind = uus_hind
        
    def get_kmhind(self):
        km = self.kmp/100*self.hind
        kmhind = km + self.hind
        return kmhind
    
    def __str__(self):
        return f"{self.tootekood} {self.nimetus} {self.get_kmhind()}"

s1 = Seade(1563, "WC-paber", 12)
print(s1)

#2. Kalkulaator
class Kalk:
    pi = 3.14        
    def summa(a1, a2):
        return a1 + a2
    def vahe(a1, a2):
        return a1 - a2
    def korrutis(a1, a2):
        return a1 * a2
    def jagatis(a1, a2):
        return a1 / a2
    def ring(a1):
        return 2 * Kalk.pi * a1

a1 = 10
a2 = 2
print("Nende summa on " + str(Kalk.summa(a1,a2)) + " , vahe on " + str(Kalk.vahe(a1,a2)) + " , korrutis on " + str(Kalk.korrutis(a1,a2)) + " , jagatis on " + str(Kalk.jagatis(a1,a2)) + " , ringi ümbermõõt esimesest arvust on " + str(Kalk.ring(a1)))