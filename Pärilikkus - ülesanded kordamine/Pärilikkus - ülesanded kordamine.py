#Reijo Türnpuu
#IT-24 Rühm 2
#12.11.2025
#Pärilikkus - ülesanded kordamine

#Raamatukogu
class Raamat:
    def __init__(self, pealkiri, autor, žanr, saadavus):
        self.pealkiri = pealkiri
        self.autor = autor
        self.žanr = žanr
        self.saadavus = saadavus

class Raamatukogu(Raamat):
    def laenutaRaamat(saadavus):
        if saadavus == "olemata":
            print("Raamatut ei ole saadaval.")
        else:
            saadavus = "olemata"
            return saadavus
    
    def tagastaRaamat(saadavus):
        if saadavus == "olemas":
            print("Raamat on juba raamatukogus.")
        else:
            saadavus = "olemas"
            return saadavus
    
    def valjastaAndmed(pealkiri, autor, žanr, saadavus):
        return f"Raamat nimega " + str(pealkiri) + " kirjutas autor " + str(autor) + ". Raamatu žanr on " + str(žanr) + " ning raamat on hetkel " + str(saadavus) + "."

raamat = Raamatukogu.valjastaAndmed("Rooma", "Sander Vare", "krimisari", "olemas")
print(raamat)
print()
saadavus = Raamatukogu.tagastaRaamat("olemas")