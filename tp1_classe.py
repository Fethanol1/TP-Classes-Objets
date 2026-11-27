class Ordinateur:
    def __init__(self, nom, ram):
        self.nom = nom
        self.ram = ram
        self.en_panne = False

    def __str__(self):
        texte = self.nom + " , " + str(self.ram) + " GB "
        return (texte)

pc1 = Ordinateur("PC01", 8)
pc2 = Ordinateur("PC02", 16)
pc3 = Ordinateur("PC04", 8)

print(pc1)
print(pc2)
print(pc3)

