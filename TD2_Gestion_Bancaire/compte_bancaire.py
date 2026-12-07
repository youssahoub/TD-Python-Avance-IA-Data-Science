
class CompteBancaire:
    def __init__(self, titulaire, solde_initial=0):
        self.titulaire = titulaire
        self.__solde = solde_initial

    # Effectuer un dépôt
    def deposer(self, montant):
        if montant > 0:
            self.__solde += montant
            print("Dépôt effectué avec succès.")
        else:
            print("Montant invalide.")

    # Effectuer un retrait
    def retirer(self, montant):
        if montant <= 0:
            print("Montant invalide.")
        elif montant > self.__solde:
            print("Solde insuffisant.")
        else:
            self.__solde -= montant
            print("Retrait effectué avec succès.")

    # Consulter le solde
    def consulter_solde(self):
        return self.__solde


# Création d'un compte
compte1 = CompteBancaire("Youssahou BIAOU", 50000)

compte1.deposer(20000)
compte1.retirer(10000)

print("Titulaire :", compte1.titulaire)
print("Solde disponible :", compte1.consulter_solde(), "FCFA")
