import numpy as np 

# tableau numpy 

# # tableau a une dimenssion avec python native
arr = np.array([1, 2, 3, 4, 5])

print(arr + 5) #ajoute +5 sur chaque valeur du tableau

print(f"c'est un tableau a {arr.ndim}") #une dimenssion

# tableau a n dimension
aray_n_dimenssion = np.array([[1, 2, 3, 4, 5],[6, 7, 8, 9, 10], [11, 12, 13, 14, 15]])

print(aray_n_dimenssion.shape) # shape permet de voir forme d'un array

print(aray_n_dimenssion.size) # permet de donner le nombre d'elements dans le tableau 

print(f"c'est un tableau a {aray_n_dimenssion.ndim}") # n dimenssion

# indexing
print(aray_n_dimenssion[0, 2]) # resultat 3 le 0 recuperer le premiere ligne et le 2 le troisieme colonne
print(aray_n_dimenssion[0, -2])





