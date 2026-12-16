import numpy as np

np.random.seed(42)

tab_n_dimension = np.random.randint(1, 100, size=(13, 13))

# tableau[ligne_debut:ligne_fin, colonne_debut:colonne_fin]
print(tab_n_dimension[0:4, 0:5])

print(tab_n_dimension)

print("------------slicing------------")

print(tab_n_dimension[5:10, 4:9])


print("------------slicing--replace--all--100------------")
tab_n_dimension[5:8, 5:8] = 100

print(tab_n_dimension)


print("------------slicing--replace--all--100--shape----------")

forme = tab_n_dimension.shape[0] // 2 

# premiere methode
tab_n_dimension[forme - 1: forme +2, forme - 1: forme +2] = 100

# deuxieme methode plus explicite
debut = forme - 1
fin = forme + 2

tab_n_dimension[debut:fin, debut:fin] = 100
print(tab_n_dimension) 


