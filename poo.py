
def additionner(a, b):
    resultat = a + b
    return resultat

# Utilisation
ma_somme = additionner(5, 3)
print(ma_somme)  # Affiche 8

# Ou direct ement
print(additionner(10, 7))  # Affiche 17


class Personne:
    def __init__(self, nom, âge):
        self.nom = nom  # Attribut
        self.âge = âge  # Attribut

    def se_presenter(self):  # Méthode
        print(f"Bonjour, je m'appelle {self.nom} et j'ai {self.âge} ans.")
        

# instanciation
moi = Personne("Alice", 30)
moi.se_presenter()  # Affiche "Bonjour, je m'appelle Alice et j'ai 30 ans."

# Heritage
def Etudiant(Personne):
    
    def __init__(self, nom, age, adresse, filiere):
