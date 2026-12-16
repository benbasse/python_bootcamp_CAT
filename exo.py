
class Rectangle:
    def __init__(self, longueur, largeur):
        self.longueur = longueur
        self.largeur = largeur



    def calculer_aire(self):
        return self.longueur * self.largeur

    def calculer_perimetre(self):
        return 2 * (self.longueur + self.largeur)


# Création d'un objet Rectangle
rectangle1 = Rectangle(10, 5)

# Affichage des résultats
print("Longueur :", rectangle1.longueur)
print("Largeur :", rectangle1.largeur)
print("Aire :", rectangle1.calculer_aire())
print("Périmètre :", rectangle1.calculer_perimetre())



class CompteBancaire:
    def __init__(self, solde):
        self.__solde = solde  # Attribut privé

    def deposer(self, montant):
        self.__solde += montant

    def retirer(self, montant):
        if montant <= self.__solde:
            self.__solde -= montant
        else:
            print("Fonds insuffisants")

    def afficher_solde(self):
        print(f"Le solde est de {self.__solde} euros.")

compte1 = CompteBancaire(10000)

# Fonction qui permet de faire un depot
valeur = int(input("Entrer une valeur : "))
compte1.deposer(valeur) 
compte1.retirer(valeur)
compte1.afficher_solde()


# Classe mère
class Animal:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age       

    def manger(self):
        print(f"{self.nom} est en train de manger.")

    def dormir(self):
        print(f"{self.nom} est en train de dormir.")


# Classe fille Chien
class Chien(Animal):
    def aboyer(self):
        print(f"{self.nom} dit : Wouf Wouf !")


# Classe fille Chat
class Chat(Animal):
    def miauler(self):
        print(f"{self.nom} dit : Miaou Miaou !")


# Création des objets
chien = Chien("Rex", 3)
chat = Chat("Minou", 2)

# Méthodes héritées
chien.manger()
chien.dormir()

# Méthodes propres aux classes filles
chien.aboyer()
chat.miauler()

chat.manger()

