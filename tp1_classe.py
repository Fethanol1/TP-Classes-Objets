class Ordinateur:
    def __init__(self, nom, ram):
        self.nom = nom 
        self.ram = ram
        self.en_panne = False

    def __str__(self):
        texte = self.nom + " (" + str(self.ram) + " Go)"
        if self.en_panne == True:
            texte = texte + " - EN PANNE"
        return (texte)

    def declarer_panne(self):
        self.en_panne = True

    def reparer(self):
        self.en_panne = False

    def est_puissant(self):
        return self.ram >= 16
    
    def ajouter_ram(self, go):
        if go > 0:
            self.ram += go
            return(True)
        else :
            return(False)
    
pc1 = Ordinateur("PC01", 8)
pc2 = Ordinateur("PC02", 16)
pc3 = Ordinateur("PC03", 4)

print(pc1)
print(pc2)
print(pc3)

pc3.ram = 8
print("La nouvelle ram du PC03 est :", pc3.ram)  

pc2.declarer_panne()
print("Le PC01 est en panne :", pc1.en_panne)
print("Le PC02 est en panne :", pc2.en_panne)
print("Le PC03 est en panne :", pc3.en_panne)

print("La ram du PC1 est supérieur ou égal à 16 :", pc1.est_puissant())
print("La ram du PC2 est supérieur ou égal à 16 :", pc2.est_puissant())
print("La ram du PC3 est supérieur ou égal à 16 :", pc3.est_puissant())

pc1.ajouter_ram(8)
print(pc1.ram)

pc1.ajouter_ram(0)
print(pc1.ram)

pc1.ajouter_ram(-4)
print(pc1.ram)

PARC = [pc1, pc2, pc3]
for pc in PARC :
    print(pc)

def nb_en_panne(parc):
    compteur_panne = 0
    for pc in parc:
        if pc.en_panne == True:
            compteur_panne += 1
    return(compteur_panne)

print("Le nombre(s) de PC en panne :", nb_en_panne(PARC))

def plus_puissant(parc):
    ram_max = 0
    nom_pc_plus_puissant = ""
    for pc in parc:
        if pc.ram > ram_max:
            ram_max = pc.ram
            nom_pc_plus_puissant = pc.nom  
    return(nom_pc_plus_puissant)

print("Le PC le plus puissant est :", plus_puissant(PARC))

donnees = [
    {"nom": "PC01", "ram": 8, "en_panne": False},
    {"nom": "PC02", "ram": 16, "en_panne": True},
    {"nom": "PC03", "ram": 4, "en_panne": False},
    {"nom": "PC04", "ram": 32, "en_panne": False},
    {"nom": "PC05", "ram": 8, "en_panne": True},
]

def creer_parc(donnees):
    PARC_2 = []
    for pc in donnees:
        pc_en_cours = Ordinateur(pc["nom"], pc["ram"])
        if pc["en_panne"] == True:
            pc_en_cours.declarer_panne()
        PARC_2.append(pc_en_cours)
        print(pc_en_cours)
    print("Le nombre(s) de PC en panne :", nb_en_panne(PARC_2))
    print("Le PC le plus puissant est :", plus_puissant(PARC_2))
    return(PARC_2)
        
creer_parc(donnees)

print("PROGRAMME DE TEST")

pc_TEST = Ordinateur("PC-TEST", 8)
pc_TEST.ajouter_ram(8)
pc_TEST.declarer_panne()
pc_TEST.reparer()
print(pc_TEST) 
# Le print doit retourner "PC-TEST" (16Go)

