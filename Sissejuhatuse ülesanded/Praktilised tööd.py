#Reijo Türnpuu
#IT-24 Rühm 2
#17.10.2025
#2.Osa: Praktilised tööd

#Tööleht 1: Klasside ja objektide loomine
class Arvuti:
    def __init__(self, mark, protsessor, malumaht):
        self.mark = mark
        self.protsessor = protsessor
        self.malumaht = malumaht

    def kirj(self):
        return f"{self.mark} {self.protsessor} {self.malumaht}"

arvuti1 = Arvuti("HP", "AMD Ryzen 7","16GB")
arvuti2 = Arvuti("Intel Core i5", "32GB", "Intel")
print(arvuti1.kirj())
print(arvuti2.kirj())
print()

#Tööleht 2: Päriluse rakendamine
class Inimene:

    class Opilane:
        def __init__(self, enimi, pnimi, vanus, email):
            self.enimi = enimi
            self.pnimi = pnimi
            self.vanus = vanus
            self.email = email
        def kirj(self):
            return f"{self.enimi} {self.pnimi} {self.vanus} {self.email}"
    
    class Opetaja:
        def __init__(self, enimi, pnimi, vanus, ryhm):
            self.enimi = enimi
            self.pnimi = pnimi
            self.vanus = vanus
            self.ryhm = ryhm
        def kirj(self):
            return f"{self.enimi} {self.pnimi} {self.vanus} {self.ryhm}"

opilane1 = Inimene.Opilane("Kevan", "Popova","17", "kevan67@gmail.com")
opetaja1 = Inimene.Opetaja("Taniel", "Nõmmik", "31", "IT")
print(opilane1.kirj())
print(opetaja1.kirj())
print()

#Tööleht 3: Polümorfism ja inkapsulatsioon
class Loom:
    def haal(self):
        print("Loom on tumm")
        
    class Koer:
        def haal(self):
            print("Auh") 
    
    class Kass:
        def haal(self):
            return self
        def __call__(self):
            print("Näu")
    
    class Lind:
        def haal(cls):
            print("Siuts")

koer = Loom.Koer()
koer.haal()
Loom.Kass().haal()()
lind = Loom.Lind().haal
lind()
kaelkirjak = Loom()
kaelkirjak.haal()