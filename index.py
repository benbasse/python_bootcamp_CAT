# import math as MATH
a = int(input("Donner la valeur de a : "))
print(a)

b = int(input("Donner la valeur de a : "))
print(b)


c = int(input("Donner la valeur de a : "))
print(c)

# on fait la verification de a 
if a == 0:
    print("la fonction n'est pas une solution de second degre")              
else:
    # on calcule delta
    delta = ( b ** 2 ) - (4 * a *c)
    print("le descriminant est ", delta)

    # on fait la verification de delta 
    if delta < 0:
        print("La foncton est un ensemble vide")

    elif delta > 0:
        xa = (-b - (delta*0.5)) / (2 * a)
        xb = (-b + (delta*0.5)) / (2 * a)
        print("deux solutions reelles qui sont : x1 =", xa, "x2 = ", xb)
    else:
        r = (-b) / (2 * a)
        
        print("une solution double : x =", r)

#  Les boucles
## affichages des nombre de 1 a 9
for i in range(10):
    print(i)

for i in range(1, 6):
    print(i)


