#Reijo Türnpuu
#IT-24 Rühm 2
#11.11.2025
#Loomade pärilikkus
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