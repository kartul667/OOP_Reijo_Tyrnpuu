#Reijo Türnpuu
#IT-24 Rühm 2
#19.11.2025
#Kujundite pärilikkus (Viimane)

class Kujund:
    pass

class Ruut(Kujund):
    def __init__(self, kylg):
        self.kylg = kylg
    
    def pindala(self):
        pind = self.kylg * self.kylg
        return pind
    
class Ring(Kujund):
    def __init__(self, kylg):
        self.kylg = kylg
    
    def pindala(self):
        return self.kylg*self.kylg*3.14
    
ruut1 = Ruut(10)
print(Ruut.pindala(ruut1))
ruut2 = Ruut(53)
print(Ruut.pindala(ruut2))
ring1 = Ring(15)
print(Ring.pindala(ring1))
ring2 = Ring(7)
print(Ring.pindala(ring2))