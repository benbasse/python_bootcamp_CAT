import numpy as np

tableau = [1, 2, 3, 4]
tableau[0]

matrice = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80],
    [90, 100, 110, 120],
    [130, 140, 150, 160]
])

## Partie 1
# afficher 10
print(matrice[0,0])

# afficher 80
print(matrice[1,3])

# afficher 110
print(matrice[2,2])

# afficher 120
print(matrice[2,3])

# afficher 150
print(matrice[3,2])

# afficher 130
print(matrice[3,0])


### partie 2
#modifier les elements 
# remplacer 60 par 600
matrice[1, 1] = 600

## remplacer 110 par 999
matrice[2, 2] = 999

## remplacer 40 par 400
matrice[0, 3] = 400

## matrice finale apres les remplacememnts
print(matrice)

## Partie 3 Indexing avec les indices negatifs
# Afficher le dernier element de la dernier ligne
print(matrice[-1, -1])

# afficher le premiere element de la dernier ligne
print(matrice[-1, -4])

# afficher le dernier element de la premiere ligne
print(matrice[-4, -1])

#afficher element 100 en utilisant les indices
print(matrice[-2, -3])

### Partie 4 Indexing avancer 
# afficher 10 70 et 150
print(matrice[[0, 1, 3], [0, 2, 2]])