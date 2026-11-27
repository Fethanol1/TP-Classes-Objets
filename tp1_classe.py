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
pc3 = Ordinateur("PC03", 4)

print(pc1)
print(pc2)
print(pc3)

pc3.ram = 8
print("La nouvelle ram du PC03 est :", pc3.ram)  

