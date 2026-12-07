
# Classe mère
class Employe:
    def __init__(self, nom, prenom, salaire_base):
        self.nom = nom
        self.prenom = prenom
        self.salaire_base = salaire_base

    def calculer_salaire(self):
        return self.salaire_base


# Première classe fille
class Developpeur(Employe):
    def __init__(self, nom, prenom, salaire_base, prime):
        super().__init__(nom, prenom, salaire_base)
        self.prime = prime

    def calculer_salaire(self):
        return self.salaire_base + self.prime


# Deuxième classe fille
class DataAnalyst(Employe):
    def __init__(self, nom, prenom, salaire_base, bonus):
        super().__init__(nom, prenom, salaire_base)
        self.bonus = bonus

    def calculer_salaire(self):
        return self.salaire_base + self.bonus


# Création des employés
employe1 = Developpeur("BIAOU", "Youssahou", 200000, 50000)

employe2 = DataAnalyst("ADJOVI", "Paul", 250000, 30000)


# Affichage des salaires
print("Développeur :", employe1.nom)
print("Salaire :", employe1.calculer_salaire(), "FCFA")

print("\nData Analyst :", employe2.nom)
print("Salaire :", employe2.calculer_salaire(), "FCFA")
