
# Classe Etudiant
class Etudiant:
    def __init__(self, matricule, nom, prenom):
        self.matricule = matricule
        self.nom = nom
        self.prenom = prenom

    def afficher(self):
        print(self.matricule, self.nom, self.prenom)


# Classe Enseignant
class Enseignant:
    def __init__(self, matricule, nom, specialite):
        self.matricule = matricule
        self.nom = nom
        self.specialite = specialite

    def afficher(self):
        print(self.nom, "-", self.specialite)


# Classe Cours
class Cours:
    def __init__(self, code, titre):
        self.code = code
        self.titre = titre
        self.enseignant = None
        self.etudiants = []

    def affecter_enseignant(self, enseignant):
        self.enseignant = enseignant

    def inscrire_etudiant(self, etudiant):
        self.etudiants.append(etudiant)

    def afficher(self):
        print("Cours :", self.titre)
        if self.enseignant:
            print("Enseignant :", self.enseignant.nom)
        print("Nombre d'étudiants :", len(self.etudiants))


# Classe Departement
class Departement:
    def __init__(self, nom):
        self.nom = nom
        self.cours = []
        self.enseignants = []
        self.etudiants = []

    def ajouter_cours(self, cours):
        self.cours.append(cours)

    def ajouter_enseignant(self, enseignant):
        self.enseignants.append(enseignant)

    def ajouter_etudiant(self, etudiant):
        self.etudiants.append(etudiant)

    def afficher(self):
        print("\nDépartement :", self.nom)
        print("Nombre de cours :", len(self.cours))
        print("Nombre d'enseignants :", len(self.enseignants))
        print("Nombre d'étudiants :", len(self.etudiants))


# Classe Universite
class Universite:
    def __init__(self, nom):
        self.nom = nom
        self.departements = []

    def ajouter_departement(self, departement):
        self.departements.append(departement)

    def afficher(self):
        print("\nUNIVERSITE :", self.nom)

        for departement in self.departements:
            departement.afficher()

            for cours in departement.cours:
                cours.afficher()


# Création de l'université
universite = Universite("Université IRGIB Africa")

# Création d'un département
departement = Departement("Procédé de Fabrication et Maintenance Industrielle")

# Création des étudiants et enseignants
etudiant1 = Etudiant("ET001", "BIAOU", "Youssahou")
enseignant1 = Enseignant("ENS001", "ADJOVI", "Informatique")

# Création d'un cours
cours1 = Cours("INF101", "Programmation Python")

# Établissement des relations
cours1.affecter_enseignant(enseignant1)
cours1.inscrire_etudiant(etudiant1)

departement.ajouter_cours(cours1)
departement.ajouter_enseignant(enseignant1)
departement.ajouter_etudiant(etudiant1)

universite.ajouter_departement(departement)

# Affichage des informations
universite.afficher()
